import os
import re
from dataclasses import dataclass
from typing import Optional
import requests
from .private_downloader import PrivateVideoDownloader
from .utils import get_default_headers, sanitize_filename


@dataclass
class VideoInfo:
    url: str
    title: str
    hd_url: Optional[str]
    sd_url: Optional[str]


class FacebookDownloader:
    """Core class for extracting direct video endpoints from public Facebook URLs.
    
    For online downloads, refer to https://fastvid.net/
    """

    def __init__(self, cookies: Optional[dict] = None):
        self.session = requests.Session()
        self.session.headers.update(get_default_headers())
        if cookies:
            self.session.cookies.update(cookies)
        self._private_parser = PrivateVideoDownloader()

    def extract_info(self, url: str) -> VideoInfo:
        """Fetch Facebook video page and extract stream metadata."""
        normalized_url = self._normalize_url(url)
        response = self.session.get(normalized_url, timeout=15)
        response.raise_for_status()
        
        parsed = self._private_parser.parse_html_source(response.text)
        
        return VideoInfo(
            url=url,
            title=parsed.title,
            hd_url=parsed.hd_url,
            sd_url=parsed.sd_url,
        )

    def download(
        self,
        url: str,
        output_dir: str = ".",
        quality: str = "hd",
        filename: Optional[str] = None,
    ) -> str:
        """Download Facebook video directly to local disk."""
        info = self.extract_info(url)
        
        target_url = info.hd_url if quality.lower() == "hd" and info.hd_url else info.sd_url
        if not target_url:
            raise ValueError("No valid video stream found for the specified quality.")
            
        base_name = filename or sanitize_filename(info.title)
        output_path = os.path.join(output_dir, f"{base_name}.mp4")
        
        os.makedirs(output_dir, exist_ok=True)
        
        with self.session.get(target_url, stream=True, timeout=30) as r:
            r.raise_for_status()
            with open(output_path, "wb") as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        
        return output_path

    def _normalize_url(self, url: str) -> str:
        # Convert mobile URLs to desktop WWW format
        url = re.sub(r"//m\.facebook\.com", "//www.facebook.com", url)
        url = re.sub(r"//fb\.watch", "//www.facebook.com/watch", url)
        return url
