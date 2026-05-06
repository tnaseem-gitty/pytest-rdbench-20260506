import youtube_dl
def test_foo():
    youtube_dl.YoutubeDL().extract_info('https://www.youtube.com/watch?v=dQw4w9WgXcQ')
