from __future__ import annotations

import json

from .models import Country, Occupation


def create_voice_manifest(country: Country, occupation: Occupation, video_script: str) -> str:
    manifest = {
        "provider": "placeholder",
        "locale": country.locale,
        "voice": f"{country.locale}-neutral",
        "format": "mp3",
        "script_title": f"{occupation.occupation_name} in {country.country_name}",
        "estimated_words": len(video_script.split()),
    }
    return json.dumps(manifest, indent=2, sort_keys=True)

