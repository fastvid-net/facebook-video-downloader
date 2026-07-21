# Facebook Video Downloader (FB Downloader)

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

A fast, lightweight, and extensible Python library and CLI tool for extracting public and private Facebook videos in HD and SD resolutions.

> 🌐 **Prefer a No-Code / Web Solution?**  
> If you don't want to run command-line tools locally, check out the free web app:  
> - **FastVid Web Tool**: [FastVid - Online Facebook Video Downloader](https://fastvid.net/)  
> - **Private Video Extractor**: [FastVid Facebook Private Video Downloader](https://fastvid.net/facebook-private-video-downloader)

---

## Key Features

- 📹 **Extract HD & SD Media Streams**: Parse direct MP4 video URLs from public Facebook posts, reels, and watch pages.
- 🔒 **Private Video Parsing**: Extract video links from page source HTML for private Facebook group/post videos.
- ⚡ **Asynchronous & Fast Downloads**: Includes multi-threaded chunked downloads with progress reporting.
- 🛠️ **CLI & Python API**: Usable both as a standalone command-line tool and as an imported Python module.
- ⚙️ **Custom User-Agent & Cookie Injection**: Bypass basic access restrictions easily.

---

## Installation

### Via Pip (Local Clone)

```bash
git clone https://github.com/your-username/facebook-video-downloader.git
cd facebook-video-downloader
pip install -e .
```

### Direct Dependencies Installation

```bash
pip install -r requirements.txt
```

---

## Quick Start & Usage

### 1. Command Line Interface (CLI)

Download a public Facebook video directly to your output folder:

```bash
# Basic download (default HD quality)
fb-downloader https://www.facebook.com/watch/?v=1234567890

# Custom output path & SD quality preference
fb-downloader https://www.facebook.com/watch/?v=1234567890 -o ./my_videos -q sd
```

#### Downloading Private Facebook Videos

For private group videos or posts restricted to friends:

1. View the page source of the private video in your browser (`ctrl+u` or `cmd+option+u`).
2. Copy the full HTML source code and save it to a local file (e.g., `private_source.html`).
3. Pass the file path to the CLI tool:

```bash
fb-downloader --private private_source.html -o ./downloads
```

> 💡 *Need a web-based private video downloader without saving HTML manually? Try [FastVid Facebook Private Video Downloader](https://fastvid.net/facebook-private-video-downloader) for a fast browser-based workflow.*

---

### 2. Python API Usage

You can also import `fb_downloader` directly into your Python scripts:

```python
from fb_downloader import FacebookDownloader, PrivateVideoDownloader

# Instantiate downloader
downloader = FacebookDownloader()

# Get video stream URLs without downloading
video_info = downloader.extract_info("https://www.facebook.com/watch/?v=1234567890")

print(f"Title: {video_info.title}")
print(f"HD URL: {video_info.hd_url}")
print(f"SD URL: {video_info.sd_url}")

# Download directly
downloader.download("https://www.facebook.com/watch/?v=1234567890", output_dir="./downloads")
```

#### Parsing Private HTML Content in Python:

```python
with open("private_source.html", "r", encoding="utf-8") as f:
    html_content = f.read()

private_parser = PrivateVideoDownloader()
result = private_parser.parse_html_source(html_content)

print(f"Extracted Private HD Stream: {result.hd_url}")
```

---

## How It Works

Facebook embeds video media streams (`hd_src`, `sd_src`, `playable_url_quality_hd`) inside serialized JSON payload objects or inline page source scripts. 

This tool performs:
1. **Request Emulation**: Sends browser-like request headers to retrieve the page payload.
2. **Regex & DOM Parsing**: Extracts direct CDN media endpoints (`.mp4` streams).
3. **Stream Saving**: Downloads chunked binary buffers with progress reporting.

For online browser-based downloads without local environment setup, visit [FastVid.net](https://fastvid.net/).

---

## Project Structure

```
facebook-video-downloader/
├── fb_downloader/
│   ├── __init__.py
│   ├── core.py
│   ├── private_downloader.py
│   ├── cli.py
│   └── utils.py
├── tests/
│   └── test_downloader.py
├── pyproject.toml
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Contributing

Contributions, bug reports, and feature requests are welcome! Feel free to open an issue or submit a pull request.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## Disclaimer

This repository is built for educational purposes. Please respect Facebook's Terms of Service and content creators' copyright policies when downloading video content.

---

## License

Distributed under the MIT License. See `LICENSE` for more information.
