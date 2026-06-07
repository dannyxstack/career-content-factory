from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Country:
    country_code: str
    country_name: str
    locale: str
    currency: str
    primary_language: str
    career_terms: str
    source_hint: str


@dataclass(frozen=True)
class Occupation:
    occupation_slug: str
    occupation_name: str
    soc_family: str
    default_skill_level: str
    canonical_tasks: str
    work_intensity: str
    suitable_for: str


@dataclass(frozen=True)
class GenerationArtifacts:
    article_markdown: str
    research_brief_markdown: str
    video_script_markdown: str
    voice_manifest_json: str
    video_manifest_json: str
