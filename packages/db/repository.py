from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import (
    ContentOutput,
    Country,
    GenerationJob,
    Occupation,
    OccupationCountryProfile,
    Source,
)
from .session import create_session_factory


def save_mvp_generation(
    artifacts: Any,
    output_dir: Path,
    database_url: str | None = None,
) -> str:
    session_factory = create_session_factory(database_url)
    with session_factory() as session:
        try:
            job_id = _save_mvp_generation(session, artifacts, output_dir)
            session.commit()
            return job_id
        except Exception:
            session.rollback()
            raise


def _save_mvp_generation(session: Session, artifacts: Any, output_dir: Path) -> str:
    research = artifacts.research_json
    metadata = artifacts.metadata_json

    country = upsert_country(session, research["country"])
    occupation = upsert_occupation(session, research["occupation"])
    profile = upsert_profile(session, occupation, country, research)
    upsert_sources(session, profile, research["sources_to_check"])

    now = datetime.now(UTC)
    job = GenerationJob(
        profile=profile,
        job_type="mvp_local_mock",
        status="running",
        input_payload={
            "occupation": research["occupation"]["slug"],
            "country": research["country"]["slug"],
            "research_status": research["research_status"],
        },
        output_path=str(output_dir),
        started_at=now,
    )
    session.add(job)
    session.flush()

    outputs = [
        ContentOutput(
            generation_job=job,
            profile=profile,
            output_type="research_json",
            output_format="json",
            title=f"{occupation.name} in {country.name} Research",
            body=json.dumps(research, indent=2, ensure_ascii=False),
            payload=research,
            file_path=str(output_dir / "research.json"),
        ),
        ContentOutput(
            generation_job=job,
            profile=profile,
            output_type="youtube_script",
            output_format="markdown",
            title=f"Long YouTube Script: {occupation.name} in {country.name}",
            body=artifacts.youtube_script_markdown,
            file_path=str(output_dir / "youtube_script.md"),
        ),
        ContentOutput(
            generation_job=job,
            profile=profile,
            output_type="short_script",
            output_format="markdown",
            title=f"Short TikTok/Reels Script: {occupation.name} in {country.name}",
            body=artifacts.short_script_markdown,
            file_path=str(output_dir / "short_script.md"),
        ),
        ContentOutput(
            generation_job=job,
            profile=profile,
            output_type="seo_article_markdown",
            output_format="markdown",
            title=metadata["title"],
            description=metadata["description"],
            tags=metadata["tags"],
            thumbnail_text=metadata["thumbnail_text"],
            body=artifacts.article_markdown,
            file_path=str(output_dir / "article.md"),
        ),
        ContentOutput(
            generation_job=job,
            profile=profile,
            output_type="metadata",
            output_format="json",
            title=metadata["title"],
            description=metadata["description"],
            tags=metadata["tags"],
            thumbnail_text=metadata["thumbnail_text"],
            body=json.dumps(metadata, indent=2, ensure_ascii=False),
            payload=metadata,
            file_path=str(output_dir / "metadata.json"),
        ),
    ]
    session.add_all(outputs)

    job.status = "completed"
    job.completed_at = now
    session.flush()
    return job.id


def upsert_country(session: Session, country_payload: dict[str, Any]) -> Country:
    country = session.scalar(select(Country).where(Country.slug == country_payload["slug"]))
    if country is None:
        country = Country(slug=country_payload["slug"])
        session.add(country)

    country.country_code = country_payload.get("code")
    country.name = country_payload["name"]
    country.locale = country_payload["locale"]
    country.currency = country_payload["currency"]
    session.flush()
    return country


def upsert_occupation(session: Session, occupation_payload: dict[str, Any]) -> Occupation:
    occupation = session.scalar(select(Occupation).where(Occupation.slug == occupation_payload["slug"]))
    if occupation is None:
        occupation = Occupation(slug=occupation_payload["slug"])
        session.add(occupation)

    occupation.name = occupation_payload["name"]
    occupation.also_known_as = occupation_payload.get("also_known_as", [])
    occupation.industry = occupation_payload.get("industry")
    occupation.skill_level = occupation_payload.get("skill_level")
    occupation.work_intensity = occupation_payload.get("work_intensity")
    occupation.suitable_for = occupation_payload.get("suitable_for", [])
    session.flush()
    return occupation


def upsert_profile(
    session: Session,
    occupation: Occupation,
    country: Country,
    research: dict[str, Any],
) -> OccupationCountryProfile:
    profile = session.scalar(
        select(OccupationCountryProfile).where(
            OccupationCountryProfile.occupation_id == occupation.id,
            OccupationCountryProfile.country_id == country.id,
        )
    )
    if profile is None:
        profile = OccupationCountryProfile(occupation=occupation, country=country)
        session.add(profile)

    profile.locale = research["country"]["locale"]
    profile.currency = research["country"]["currency"]
    profile.summary = research["summary"]
    profile.research_payload = research
    profile.typical_tasks = research["typical_tasks"]
    profile.entry_pathways = research["entry_pathways"]
    profile.licensing_notes = research["licensing_notes"]
    profile.salary_notes = research["salary_notes"]
    profile.demand_signals = research["demand_signals"]
    profile.skills = research["skills"]
    profile.content_caveats = research["content_caveats"]
    session.flush()
    return profile


def upsert_sources(session: Session, profile: OccupationCountryProfile, source_names: list[str]) -> None:
    for index, source_name in enumerate(source_names, start=1):
        source = session.scalar(
            select(Source).where(
                Source.occupation_country_profile_id == profile.id,
                Source.source_name == source_name,
            )
        )
        if source is None:
            source = Source(profile=profile, source_name=source_name)
            session.add(source)

        source.source_type = "official_or_reputable"
        source.notes = "Local mock source placeholder to verify before publishing."
        source.priority = index
