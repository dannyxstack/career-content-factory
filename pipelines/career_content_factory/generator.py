from __future__ import annotations

from pathlib import Path

from .models import GenerationArtifacts
from .research import build_research_prompt, create_research_brief
from .script_generation import create_article, create_video_script
from .seeds import get_country, get_occupation
from .video_assembly import create_video_manifest
from .voice_generation import create_voice_manifest


def generate_content(country_code: str, occupation_slug: str) -> GenerationArtifacts:
    country = get_country(country_code)
    occupation = get_occupation(occupation_slug)

    research_prompt = build_research_prompt(country, occupation)
    research_brief = create_research_brief(country, occupation)
    article = create_article(country, occupation, research_brief)
    video_script = create_video_script(country, occupation, article)
    voice_manifest = create_voice_manifest(country, occupation, video_script)
    video_manifest = create_video_manifest(country, occupation)

    return GenerationArtifacts(
        article_markdown=article,
        research_brief_markdown=research_prompt + "\n\n---\n\n" + research_brief,
        video_script_markdown=video_script,
        voice_manifest_json=voice_manifest,
        video_manifest_json=video_manifest,
    )


def write_artifacts(
    artifacts: GenerationArtifacts,
    country_code: str,
    occupation_slug: str,
    output_dir: Path,
) -> Path:
    target_dir = output_dir / country_code.upper() / occupation_slug
    target_dir.mkdir(parents=True, exist_ok=True)

    files = {
        "article.md": artifacts.article_markdown,
        "research_brief.md": artifacts.research_brief_markdown,
        "video_script.md": artifacts.video_script_markdown,
        "voice_manifest.json": artifacts.voice_manifest_json,
        "video_manifest.json": artifacts.video_manifest_json,
    }
    for filename, content in files.items():
        (target_dir / filename).write_text(content + "\n", encoding="utf-8")

    return target_dir

