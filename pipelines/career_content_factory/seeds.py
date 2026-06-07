from __future__ import annotations

import csv
from pathlib import Path

from .models import Country, Occupation


REPO_ROOT = Path(__file__).resolve().parents[2]
SEED_DIR = REPO_ROOT / "data" / "seeds"


def load_countries(seed_dir: Path = SEED_DIR) -> dict[str, Country]:
    with (seed_dir / "countries.csv").open(newline="", encoding="utf-8") as file:
        return {
            row["country_code"].upper(): Country(**row)
            for row in csv.DictReader(file)
        }


def load_occupations(seed_dir: Path = SEED_DIR) -> dict[str, Occupation]:
    with (seed_dir / "occupations.csv").open(newline="", encoding="utf-8") as file:
        return {
            row["occupation_slug"]: Occupation(**row)
            for row in csv.DictReader(file)
        }


def get_country(country_code: str) -> Country:
    countries = load_countries()
    normalized = country_code.upper()
    if normalized not in countries:
        supported = ", ".join(sorted(countries))
        raise ValueError(f"Unsupported country '{country_code}'. Supported countries: {supported}")
    return countries[normalized]


def get_occupation(occupation_slug: str) -> Occupation:
    occupations = load_occupations()
    if occupation_slug not in occupations:
        supported = ", ".join(sorted(occupations))
        raise ValueError(f"Unsupported occupation '{occupation_slug}'. Supported occupations: {supported}")
    return occupations[occupation_slug]

