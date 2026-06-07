from __future__ import annotations

from .models import Country, Occupation
from .templates import render_template


def build_research_prompt(country: Country, occupation: Occupation) -> str:
    return render_template(
        "research_brief.md",
        {
            "country_code": country.country_code,
            "country_name": country.country_name,
            "locale": country.locale,
            "occupation_name": occupation.occupation_name,
            "soc_family": occupation.soc_family,
        },
    )


def create_research_brief(country: Country, occupation: Occupation) -> str:
    tasks = occupation.canonical_tasks.replace("; ", "\n- ")
    return (
        f"# Research Brief: {occupation.occupation_name} in {country.country_name}\n\n"
        f"Official source starting point: {country.source_hint}.\n\n"
        f"## Country Terms\n\n"
        f"Use these search terms: {country.career_terms}.\n\n"
        f"## Typical Work\n\n"
        f"- {tasks}\n\n"
        f"## Verification Checklist\n\n"
        f"- Confirm education and licensing rules for {country.country_name}.\n"
        f"- Verify salary ranges in {country.currency} from official or reputable sources.\n"
        f"- Check whether regional, state, provincial, or professional registration rules apply.\n"
    )

