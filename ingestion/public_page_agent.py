"""Respectful public-page ingestion template for school/city court pages."""

from __future__ import annotations

import time
import urllib.parse
import urllib.robotparser
from dataclasses import dataclass

import requests
from bs4 import BeautifulSoup


USER_AGENT = "VolleyScoutResearchBot/0.1 (+contact@example.com)"


@dataclass(frozen=True)
class PageFetch:
    url: str
    allowed: bool
    status_code: int | None
    text: str


def allowed_by_robots(url: str) -> bool:
    parsed = urllib.parse.urlparse(url)
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
    parser = urllib.robotparser.RobotFileParser()
    parser.set_url(robots_url)
    try:
        parser.read()
    except Exception:
        return False
    return parser.can_fetch(USER_AGENT, url)


def fetch_page(url: str, delay_seconds: float = 2.0) -> PageFetch:
    if not allowed_by_robots(url):
        return PageFetch(url=url, allowed=False, status_code=None, text="")
    time.sleep(delay_seconds)
    response = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=20)
    return PageFetch(url=url, allowed=True, status_code=response.status_code, text=response.text)


def extract_visible_text(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    return " ".join(soup.get_text(" ").split())


def extract_court_candidate(url: str, html: str) -> dict[str, str]:
    text = extract_visible_text(html)
    lowered = text.lower()
    reservation_terms = ["reservation", "booking", "rental", "volleyball", "court", "gym"]
    score = sum(1 for term in reservation_terms if term in lowered)
    return {
        "source": "public_page",
        "evidence_url": url,
        "confidence_hint": str(score),
        "text": text[:1500],
    }


if __name__ == "__main__":
    raise SystemExit("Import this module from a scheduled ingestion worker.")
