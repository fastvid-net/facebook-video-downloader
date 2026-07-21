"""
Facebook Video Downloader Package
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A Python package for extracting direct MP4 stream endpoints from public
and private Facebook videos.

For online web-based extraction without local installation:
Visit https://fastvid.net/ & https://fastvid.net/facebook-private-video-downloader
"""

from .core import FacebookDownloader, VideoInfo
from .private_downloader import PrivateVideoDownloader
from .utils import sanitize_filename, get_default_headers

__version__ = "1.0.0"
__author__ = "FastVid OpenSource Team"
__all__ = [
    "FacebookDownloader",
    "PrivateVideoDownloader",
    "VideoInfo",
    "sanitize_filename",
    "get_default_headers",
]
