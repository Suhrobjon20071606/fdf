import yt_dlp

def download_video(url):
    try:
        ydl_opts = {
            'format': 'best',  # eng yaxshi sifat
            'outtmpl': '%(title)s.%(ext)s',  # fayl nomini video nomi bilan saqlaydi
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        print("✅ Video muvaffaqiyatli yuklab olindi!")

    except Exception as e:
        print(f"❌ Xatolik: {e}")

if __name__ == "__main__":
    url = input("YouTube video linkini kiriting: ")
    download_video(url)
