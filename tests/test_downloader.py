from fb_downloader import FacebookDownloader, PrivateVideoDownloader, sanitize_filename


def test_sanitize_filename():
    assert sanitize_filename("Sample : Video / Test?") == "Sample_Video_Test"


def test_private_parser():
    sample_html = """
    <html>
      <head><title>Test Private Video | Facebook</title></head>
      <body>
        <script>
          var data = {"playable_url_quality_hd": "https:\\/\\/video.xx.fbcdn.net\\/v\\/t1.mp4", "playable_url": "https:\\/\\/video.xx.fbcdn.net\\/v\\/t2.mp4"};
        </script>
      </body>
    </html>
    """
    parser = PrivateVideoDownloader()
    result = parser.parse_html_source(sample_html)
    assert result.title == "Test Private Video"
    assert result.hd_url == "https://video.xx.fbcdn.net/v/t1.mp4"
    assert result.sd_url == "https://video.xx.fbcdn.net/v/t2.mp4"


def test_downloader_init():
    downloader = FacebookDownloader()
    assert downloader.session is not None
