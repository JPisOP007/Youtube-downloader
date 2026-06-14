import yt_dlp
from sys import argv

link = argv[1]

ydl_opts = {
    'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]',
    'outtmpl': r'C:\Users\asus\pyauto\Youtube-downloader\output\%(title)s.%(ext)s',
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(link, download=True)
    print("Title:", info['title'])
    print("Views:", info['view_count'])