"""Build the sample normalized court dataset for the static demo."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT_JSON = ROOT / "data" / "courts.json"
OUT_JS = ROOT / "data" / "courts.js"


COURTS = [
    {
        "id": "ntu-sports-center",
        "name": "NTU Sports Center Volleyball Court",
        "area": "Da'an, Taipei",
        "type": "Indoor",
        "access": "Reservation",
        "price": "NT$900/hr estimate",
        "confidence": 92,
        "distanceKm": 0.8,
        "availability": ["Mon 18:00-20:00", "Wed 20:00-22:00", "Sat 10:00-12:00"],
        "reservation": "University sports-center booking portal",
        "contact": "sports@ntu.edu.tw",
        "features": ["Wood floor", "Lighting", "Changing room", "Net included"],
        "sentiment": "Reliable indoor option, but peak evening slots disappear fast.",
        "sources": ["Official sports center page", "Google Places API candidate", "User verification"],
    },
    {
        "id": "daan-park-outdoor",
        "name": "Daan Park Outdoor Court",
        "area": "Da'an, Taipei",
        "type": "Outdoor",
        "access": "Walk-in",
        "price": "Free",
        "confidence": 78,
        "distanceKm": 1.4,
        "availability": ["Daily sunrise-22:00", "Crowded Tue/Thu nights"],
        "reservation": "No formal booking; first come first served",
        "contact": "City park office",
        "features": ["Outdoor", "Public lights", "Nearby MRT", "Shared use"],
        "sentiment": "Easy to reach and free, but availability is uncertain after work.",
        "sources": ["City park page", "Community reports", "Manual verification"],
    },
    {
        "id": "xinsheng-gym",
        "name": "Xinsheng Activity Center Court",
        "area": "Zhongzheng, Taipei",
        "type": "Indoor",
        "access": "Reservation",
        "price": "NT$700/hr estimate",
        "confidence": 84,
        "distanceKm": 2.1,
        "availability": ["Tue 19:00-21:00", "Fri 18:00-20:00", "Sun 14:00-17:00"],
        "reservation": "Call activity center or submit online form",
        "contact": "+886-2-0000-1234",
        "features": ["Indoor", "Rubber floor", "Beginner friendly", "Equipment rental"],
        "sentiment": "Good value for casual groups; booking instructions are scattered.",
        "sources": ["Activity center page", "Facebook page announcement", "Phone verification"],
    },
    {
        "id": "gongguan-school",
        "name": "Gongguan School Gym Court",
        "area": "Wenshan, Taipei",
        "type": "Indoor",
        "access": "Permission",
        "price": "Partner quote required",
        "confidence": 67,
        "distanceKm": 3.6,
        "availability": ["Weekends only", "School calendar blackout dates"],
        "reservation": "Email school facilities office at least 7 days ahead",
        "contact": "facilities@example.edu.tw",
        "features": ["Indoor", "Full-size court", "Limited public access"],
        "sentiment": "Likely useful for organized teams, but requires human confirmation.",
        "sources": ["School facilities page", "User-submitted lead"],
    },
    {
        "id": "riverside-sand",
        "name": "Riverside Sand Volleyball Area",
        "area": "Zhongshan, Taipei",
        "type": "Beach",
        "access": "Walk-in",
        "price": "Free",
        "confidence": 73,
        "distanceKm": 4.2,
        "availability": ["Daily daylight", "Weather dependent"],
        "reservation": "No reservation; check weather and local events",
        "contact": "Riverside park office",
        "features": ["Sand", "Outdoor", "Casual play", "No roof"],
        "sentiment": "Great for beach volleyball practice when weather is good.",
        "sources": ["Park notice page", "Community photos", "User verification"],
    },
]


def main() -> None:
    OUT_JSON.write_text(json.dumps(COURTS, indent=2) + "\n", encoding="utf-8")
    OUT_JS.write_text("window.COURT_DATA = " + json.dumps(COURTS, indent=2) + ";\n", encoding="utf-8")
    print(f"Wrote {OUT_JSON}")
    print(f"Wrote {OUT_JS}")


if __name__ == "__main__":
    main()
