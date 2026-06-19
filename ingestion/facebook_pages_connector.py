"""Meta Facebook Pages API connector template for VolleyScout.

Use this only for pages and permissions allowed by Meta's platform policies.
In production, store page/post IDs, timestamps, and extracted reservation facts,
not private user data.
"""

from __future__ import annotations

import os
from typing import Any

import requests


GRAPH_BASE = "https://graph.facebook.com/v20.0"


def fetch_page_posts(page_id: str, limit: int = 20) -> list[dict[str, Any]]:
    token = os.environ["FACEBOOK_PAGE_ACCESS_TOKEN"]
    fields = "id,message,created_time,permalink_url"
    response = requests.get(
        f"{GRAPH_BASE}/{page_id}/posts",
        params={"access_token": token, "fields": fields, "limit": limit},
        timeout=20,
    )
    response.raise_for_status()
    return response.json().get("data", [])


def extract_reservation_clues(posts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    keywords = ("volleyball", "court", "reservation", "booking", "rental", "open gym")
    clues = []
    for post in posts:
        message = post.get("message") or ""
        lowered = message.lower()
        if any(keyword in lowered for keyword in keywords):
            clues.append(
                {
                    "source": "facebook_pages_api",
                    "source_id": post.get("id"),
                    "published_at": post.get("created_time"),
                    "evidence_url": post.get("permalink_url"),
                    "text": message[:1000],
                }
            )
    return clues


if __name__ == "__main__":
    page = os.environ.get("FACEBOOK_PAGE_ID", "")
    if not page:
        raise SystemExit("Set FACEBOOK_PAGE_ID before running.")
    for clue in extract_reservation_clues(fetch_page_posts(page)):
        print(clue)
