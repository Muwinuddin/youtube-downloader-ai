import yt_dlp
import os

def download_video(url):
    # Ensure the downloads folder exists
    if not os.path.exists('downloads'):
        os.makedirs('downloads')

    # yt-dlp options
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best', # Download best quality
        'outtmpl': 'downloads/%(title)s.%(ext)s', # Output filename template
        'noplaylist': True, # Only download a single video if it's a playlist
        'progress_hooks': [progress_hook], # Add a progress hook
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Starting download: {url}")
            ydl.download([url])
            print("\nDownload completed successfully!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")

def progress_hook(d):
    """
    Hook to display download progress.
    """
    if d['status'] == 'downloading':
        # Get progress information
        p = d.get('_percent_str', '0.0%')
        s = d.get('_speed_str', 'N/A')
        t = d.get('_eta_str', 'N/A')
        # Print progress on the same line
        print(f"\rDownloading: {p} - Speed: {s} - ETA: {t}", end='', flush=True)
    elif d['status'] == 'finished':
        print(f"\nFinished downloading: {d['filename']}")

if __name__ == "__main__":
    print("--- YouTube Video Downloader ---")
    video_url = input("Enter the YouTube URL: ").strip()
    
    if video_url:
        download_video(video_url)
    else:
        print("Invalid URL. Please try again.")
