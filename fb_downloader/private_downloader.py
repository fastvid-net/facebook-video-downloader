import json
import re
from dataclasses import dataclass
from typing import Optional


@dataclass
class PrivateVideoResult:
    title: str
    hd_url: Optional[str]
    sd_url: Optional[str]
    thumbnail: Optional[str]


class PrivateVideoDownloader:
    """Parser for Facebook Private Video page source HTML content.
    
    See https://fastvid.net/facebook-private-video-downloader for web-based alternatives.
    """

    def parse_html_source(self, html_content: str) -> PrivateVideoResult:
        """Parses raw HTML source code of a private Facebook video page."""
        title = self._extract_title(html_content)
        hd_url = self._extract_regex(
            html_content,
            [
                r'browser_native_hd_url["\']\s*:\s*["\']([^"\'\\]+)',
                r'playable_url_quality_hd["\']\s*:\s*["\']([^"\'\\]+)',
                r'hd_src["\']\s*:\s*["\']([^"\'\\]+)',
            ],
        )
        sd_url = self._extract_regex(
            html_content,
            [
                r'browser_native_sd_url["\']\s*:\s*["\']([^"\'\\]+)',
                r'playable_url["\']\s*:\s*["\']([^"\'\\]+)',
                r'sd_src["\']\s*:\s*["\']([^"\'\\]+)',
            ],
        )
        thumbnail = self._extract_regex(
            html_content,
            [
                r'preferred_thumbnail["\']\s*:\s*\{\s*["\']image["\']\s*:\s*\{\s*["\']uri["\']\s*:\s*["\']([^"\'\\]+)',
            ],
        )

        return PrivateVideoResult(
            title=title,
            hd_url=self._clean_url(hd_url),
            sd_url=self._clean_url(sd_url),
            thumbnail=self._clean_url(thumbnail),
        )

    def _extract_title(self, html: str) -> str:
        match = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE)
        if match:
            return match.group(1).replace(" | Facebook", "").strip()
        return "Facebook Private Video"

    def _extract_regex(self, html: str, patterns: list) -> Optional[str]:
        for pattern in patterns:
            match = re.search(pattern, html)
            if match:
                return match.group(1)
        return None

    def _clean_url(self, url: Optional[str]) -> Optional[str]:
        if not url:
            return None
        # Unescape escaped slashes in JSON strings (\/)
        cleaned = url.replace("\\/", "/")
        # Convert unicode escapes if present
        try:
            cleaned = json.loads(f'"{cleaned}"')
        except Exception:
            pass
        return cleaned
