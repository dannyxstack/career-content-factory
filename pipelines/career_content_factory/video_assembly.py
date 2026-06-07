from __future__ import annotations

import json

from .models import Country, Occupation


def create_video_manifest(country: Country, occupation: Occupation) -> str:
    manifest = {
        "format": "vertical_1080x1920",
        "country_code": country.country_code,
        "occupation_slug": occupation.occupation_slug,
        "scenes": [
            {
                "id": "hook",
                "duration_seconds": 5,
                "visual": "occupation title card",
            },
            {
                "id": "duties",
                "duration_seconds": 12,
                "visual": "animated bullet list",
            },
            {
                "id": "country_specifics",
                "duration_seconds": 10,
                "visual": "map and verification checklist",
            },
            {
                "id": "cta",
                "duration_seconds": 5,
                "visual": "website URL and next step",
            },
        ],
    }
    return json.dumps(manifest, indent=2, sort_keys=True)

