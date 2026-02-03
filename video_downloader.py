#!/usr/bin/env python3
"""
Video Downloader Utility

A command-line tool to download videos from YouTube and other supported sites.
Uses yt-dlp under the hood.
"""

import argparse
import sys
import os
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    print("Error: yt-dlp is not installed. Run: pip install yt-dlp")
    sys.exit(1)


def create_progress_hook():
    """Create a progress hook to display download progress."""
    def progress_hook(d):
        if d['status'] == 'downloading':
            percent = d.get('_percent_str', 'N/A')
            speed = d.get('_speed_str', 'N/A')
            eta = d.get('_eta_str', 'N/A')
            print(f"\rDownloading: {percent} at {speed} ETA: {eta}    ", end='', flush=True)
        elif d['status'] == 'finished':
            print(f"\nDownload complete. Processing...")
    return progress_hook


def get_format_string(quality: str, audio_only: bool) -> str:
    """Get the yt-dlp format string based on user preferences."""
    if audio_only:
        return 'bestaudio/best'

    quality_map = {
        'best': 'bestvideo+bestaudio/best',
        '1080': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',
        '720': 'bestvideo[height<=720]+bestaudio/best[height<=720]',
        '480': 'bestvideo[height<=480]+bestaudio/best[height<=480]',
        '360': 'bestvideo[height<=360]+bestaudio/best[height<=360]',
        'worst': 'worstvideo+worstaudio/worst',
    }
    return quality_map.get(quality, quality_map['best'])


def download_video(url: str, output_dir: str = '.', quality: str = 'best',
                   audio_only: bool = False, playlist: bool = False,
                   subtitles: bool = False, verbose: bool = False) -> bool:
    """
    Download a video from the given URL.

    Args:
        url: The video URL to download
        output_dir: Directory to save the downloaded file
        quality: Video quality (best, 1080, 720, 480, 360, worst)
        audio_only: Download only audio
        playlist: Download entire playlist if URL is a playlist
        subtitles: Download subtitles if available
        verbose: Show verbose output

    Returns:
        True if download was successful, False otherwise
    """
    # Ensure output directory exists
    output_path = Path(output_dir).resolve()
    output_path.mkdir(parents=True, exist_ok=True)

    # Configure output template
    if audio_only:
        output_template = str(output_path / '%(title)s.%(ext)s')
    else:
        output_template = str(output_path / '%(title)s.%(ext)s')

    # Build yt-dlp options
    ydl_opts = {
        'format': get_format_string(quality, audio_only),
        'outtmpl': output_template,
        'progress_hooks': [create_progress_hook()],
        'noplaylist': not playlist,
        'ignoreerrors': True,
        'quiet': not verbose,
        'no_warnings': not verbose,
    }

    # Add audio extraction options
    if audio_only:
        ydl_opts['postprocessors'] = [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }]

    # Add subtitle options
    if subtitles:
        ydl_opts['writesubtitles'] = True
        ydl_opts['writeautomaticsub'] = True
        ydl_opts['subtitleslangs'] = ['en']

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Fetching video info from: {url}")
            ydl.download([url])
        print(f"\nSaved to: {output_path}")
        return True
    except Exception as e:
        print(f"\nError downloading video: {e}")
        return False


def list_formats(url: str) -> None:
    """List available formats for a video URL."""
    ydl_opts = {
        'listformats': True,
        'quiet': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"Error fetching formats: {e}")


def get_video_info(url: str) -> dict:
    """Get information about a video without downloading it."""
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return info
    except Exception as e:
        print(f"Error fetching video info: {e}")
        return {}


def main():
    parser = argparse.ArgumentParser(
        description='Download videos from YouTube and other supported sites.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s https://www.youtube.com/watch?v=VIDEO_ID
  %(prog)s -q 720 -o ~/Videos https://www.youtube.com/watch?v=VIDEO_ID
  %(prog)s --audio-only https://www.youtube.com/watch?v=VIDEO_ID
  %(prog)s --playlist https://www.youtube.com/playlist?list=PLAYLIST_ID
  %(prog)s --info https://www.youtube.com/watch?v=VIDEO_ID
  %(prog)s --formats https://www.youtube.com/watch?v=VIDEO_ID
        """
    )

    parser.add_argument('url', help='Video URL to download')
    parser.add_argument('-o', '--output', default='./downloads',
                        help='Output directory (default: ./downloads)')
    parser.add_argument('-q', '--quality', default='best',
                        choices=['best', '1080', '720', '480', '360', 'worst'],
                        help='Video quality (default: best)')
    parser.add_argument('-a', '--audio-only', action='store_true',
                        help='Download audio only (as MP3)')
    parser.add_argument('-p', '--playlist', action='store_true',
                        help='Download entire playlist')
    parser.add_argument('-s', '--subtitles', action='store_true',
                        help='Download subtitles if available')
    parser.add_argument('-v', '--verbose', action='store_true',
                        help='Show verbose output')
    parser.add_argument('--info', action='store_true',
                        help='Show video info without downloading')
    parser.add_argument('--formats', action='store_true',
                        help='List available formats')

    args = parser.parse_args()

    # Handle info-only modes
    if args.formats:
        list_formats(args.url)
        return

    if args.info:
        info = get_video_info(args.url)
        if info:
            print(f"Title: {info.get('title', 'N/A')}")
            print(f"Channel: {info.get('channel', 'N/A')}")
            print(f"Duration: {info.get('duration_string', 'N/A')}")
            print(f"View count: {info.get('view_count', 'N/A'):,}")
            print(f"Upload date: {info.get('upload_date', 'N/A')}")
            print(f"Description: {info.get('description', 'N/A')[:200]}...")
        return

    # Download the video
    success = download_video(
        url=args.url,
        output_dir=args.output,
        quality=args.quality,
        audio_only=args.audio_only,
        playlist=args.playlist,
        subtitles=args.subtitles,
        verbose=args.verbose
    )

    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
