"""Google Places API connector template for VolleyScout.

This module intentionally uses the official Places API instead of scraping
Google Maps pages. Store only fields permitted by the active Google Maps
Platform terms and refresh/cache them according to those terms.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any

import requests


PLACES_TEXT_SEARCH_URL = "https://places.googleapis.com/v1/places:searchText"


@dataclass(frozen=True)
class PlacesQuery:
    text_query: str
    latitude: float
    longitude: float
    radius_meters: int = 5000


def search_places(query: PlacesQuery) -> list[dict[str, Any]]:
    api_key = os.environ["GOOGLE_MAPS_API_KEY"]
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": api_key,
        "X-Goog-FieldMask": ",".join(
            [
                "places.id",
                "places.displayName",
                "places.formattedAddress",
                "places.location",
                "places.regularOpeningHours",
                "places.websiteUri",
                "places.nationalPhoneNumber",
                "places.rating",
                "places.userRatingCount",
            ]
        ),
    }
    body = {
        "textQuery": query.text_query,
        "locationBias": {
            "circle": {
                "center": {"latitude": query.latitude, "longitude": query.longitude},
                "radius": query.radius_meters,
            }
        },
    }
    response = requests.post(PLACES_TEXT_SEARCH_URL, headers=headers, json=body, timeout=20)
    response.raise_for_status()
    return response.json().get("places", [])


def to_raw_records(places: list[dict[str, Any]]) -> list[dict[str, Any]]:
    records = []
    for place in places:
        records.append(
            {
                "source": "google_places_api",
                "source_id": place.get("id"),
                "name": place.get("displayName", {}).get("text"),
                "address": place.get("formattedAddress"),
                "location": place.get("location"),
                "hours": place.get("regularOpeningHours"),
                "website": place.get("websiteUri"),
                "phone": place.get("nationalPhoneNumber"),
                "rating": place.get("rating"),
                "rating_count": place.get("userRatingCount"),
            }
        )
    return records


if __name__ == "__main__":
    sample_query = PlacesQuery("volleyball court near National Taiwan University", 25.0173, 121.5398)
    for record in to_raw_records(search_places(sample_query)):
        print(record)
