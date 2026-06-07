from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[2]
MOCK_DATA_PATH = REPO_ROOT / "data" / "mock" / "career_content.json"


@dataclass(frozen=True)
class MvpArtifacts:
    research_json: dict[str, Any]
    youtube_script_markdown: str
    short_script_markdown: str
    article_markdown: str
    metadata_json: dict[str, Any]


def generate_mvp_workflow(occupation: str, country: str) -> MvpArtifacts:
    record = load_mock_record(occupation=occupation, country=country)
    occupation_data = record["occupation"]
    country_data = record["country"]
    research = build_research_json(record)
    metadata = build_metadata(record)

    return MvpArtifacts(
        research_json=research,
        youtube_script_markdown=build_youtube_script(record, research),
        short_script_markdown=build_short_script(record, research),
        article_markdown=build_article(record, research, metadata),
        metadata_json=metadata,
    )


def write_mvp_artifacts(
    artifacts: MvpArtifacts,
    occupation: str,
    country: str,
    output_dir: Path,
) -> Path:
    target_dir = output_dir / slugify(country) / slugify(occupation)
    target_dir.mkdir(parents=True, exist_ok=True)

    (target_dir / "research.json").write_text(
        json.dumps(artifacts.research_json, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (target_dir / "youtube_script.md").write_text(
        artifacts.youtube_script_markdown + "\n",
        encoding="utf-8",
    )
    (target_dir / "short_script.md").write_text(
        artifacts.short_script_markdown + "\n",
        encoding="utf-8",
    )
    (target_dir / "article.md").write_text(
        artifacts.article_markdown + "\n",
        encoding="utf-8",
    )
    (target_dir / "metadata.json").write_text(
        json.dumps(artifacts.metadata_json, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    return target_dir


def load_mock_record(occupation: str, country: str) -> dict[str, Any]:
    data = json.loads(MOCK_DATA_PATH.read_text(encoding="utf-8"))
    country_key = slugify(country)
    occupation_key = slugify(occupation)

    try:
        return data[country_key][occupation_key]
    except KeyError as error:
        supported = describe_supported_records(data)
        raise ValueError(
            f"Unsupported MVP input: occupation='{occupation}', country='{country}'. "
            f"Supported pairs: {supported}"
        ) from error


def build_research_json(record: dict[str, Any]) -> dict[str, Any]:
    occupation = record["occupation"]
    country = record["country"]
    research = record["research"]

    return {
        "occupation": occupation,
        "country": country,
        "research_status": "local_mock",
        "summary": research["summary"],
        "typical_tasks": research["typical_tasks"],
        "entry_pathways": research["entry_pathways"],
        "licensing_notes": research["licensing_notes"],
        "salary_notes": research["salary_notes"],
        "demand_signals": research["demand_signals"],
        "skills": research["skills"],
        "sources_to_check": research["sources_to_check"],
        "content_caveats": research["content_caveats"],
    }


def build_youtube_script(record: dict[str, Any], research: dict[str, Any]) -> str:
    occupation_name = record["occupation"]["name"]
    country_name = record["country"]["name"]
    tasks = "\n".join(f"- {task}" for task in research["typical_tasks"])
    pathways = "\n".join(f"- {pathway}" for pathway in research["entry_pathways"])
    licensing = "\n".join(f"- {note}" for note in research["licensing_notes"])
    skills = ", ".join(research["skills"])

    return f"""# Long YouTube Script: How to Become an {occupation_name} in {country_name}

## Video Goal

Help viewers understand what electricians do in Australia, how the training pathway works, what licensing checks matter, and what to verify before choosing this career.

## Hook

If you are thinking about becoming an electrician in Australia, the big thing to know is this: it is a practical trade with strong real-world demand, but it is also licensed work. That means the pathway matters. You need the right training, supervised experience, and state or territory approval before you can legally do many types of electrical work.

## Intro

In this video, we will cover what electricians actually do, how people usually enter the trade, what skills employers look for, what to know about pay and demand, and the licensing traps to avoid. This is based on local mock research for the MVP workflow, so exact salary figures and regulator links should be verified before publishing.

## What Electricians Do

{research["summary"]}

Typical tasks include:

{tasks}

## Training Pathway

The common path is an apprenticeship. That usually means paid work with an employer while completing formal vocational training.

Key pathway notes:

{pathways}

## Licensing and Safety

Electrical work is not a casual DIY career path in Australia. Licensing exists because mistakes can cause fires, injuries, property damage, and serious safety risks.

Important checks:

{licensing}

## Skills Employers Look For

Employers usually care about more than just technical knowledge. Strong candidates show reliability, safety awareness, and the ability to solve problems on site.

Core skills to build: {skills}.

## Demand and Opportunities

Electricians can work across residential construction, commercial buildings, maintenance, industrial sites, infrastructure, and renewable energy projects. Solar, batteries, and EV charging can also create specialist opportunities, but requirements and demand vary by region.

## Salary Notes

Use Australian dollars when discussing pay. Apprentice, newly licensed, and experienced electrician earnings can be very different, so exact numbers should be checked against current labour market data, awards, and job ads.

## Closing

If you want to become an electrician in Australia, start by checking apprenticeship options, VET requirements, and the licensing regulator in your state or territory. Then compare real job ads to see what employers near you are asking for right now.
"""


def build_short_script(record: dict[str, Any], research: dict[str, Any]) -> str:
    occupation_name = record["occupation"]["name"]
    country_name = record["country"]["name"]

    return f"""# Short TikTok/Reels Script: {occupation_name} in {country_name}

## Length

35-45 seconds

## Script

Hook: Want to become an electrician in Australia? Here are three things to know before you start.

Beat 1: Electricians install, test, maintain, and repair wiring, switchboards, lighting, and electrical systems.

Beat 2: The usual pathway is an electrical apprenticeship plus vocational training, often through a Certificate III pathway.

Beat 3: Electrical work is licensed. Check your state or territory regulator before assuming you can work independently.

Beat 4: Demand can come from construction, maintenance, renewable energy, solar, batteries, and EV charging, but local demand varies.

Close: Before you choose the trade, check apprenticeship options, licensing rules, and current Australian job ads.

## On-Screen Text

- Electrician career in Australia
- Apprenticeship + training
- Licensed trade
- Check local regulator

## Creator Notes

Do not quote exact salary numbers until they are verified. Mention that licensing varies by state and territory.
"""


def build_article(
    record: dict[str, Any],
    research: dict[str, Any],
    metadata: dict[str, Any],
) -> str:
    occupation_name = record["occupation"]["name"]
    country_name = record["country"]["name"]
    tasks = "\n".join(f"- {task}" for task in research["typical_tasks"])
    pathways = "\n".join(f"- {pathway}" for pathway in research["entry_pathways"])
    licensing = "\n".join(f"- {note}" for note in research["licensing_notes"])
    demand = "\n".join(f"- {signal}" for signal in research["demand_signals"])
    sources = "\n".join(f"- {source}" for source in research["sources_to_check"])

    return f"""---
title: "{metadata["title"]}"
description: "{metadata["description"]}"
tags: {metadata["tags"]}
---

# How to Become an {occupation_name} in {country_name}

{research["summary"]}

## What Does an {occupation_name} Do?

Typical duties include:

{tasks}

## How to Become an {occupation_name} in {country_name}

The common entry pathway is an apprenticeship that combines paid supervised work with formal vocational training.

{pathways}

## Licensing Requirements

Electrical work is licensed in Australia. Before publishing or making a career decision, check the rules for the state or territory where you plan to work.

{licensing}

## Skills Employers Look For

Employers commonly look for:

{", ".join(research["skills"])}.

## Salary and Job Outlook

Salary should be discussed in AUD and verified before publishing exact figures. Apprentice, newly licensed, and experienced electricians may have very different earnings.

Demand signals to investigate:

{demand}

## Sources to Verify Before Publishing

{sources}

## FAQ

### Can I work as an electrician in Australia without a licence?

Electrical work is licensed. You should check the relevant state or territory regulator before doing electrical work independently.

### Is an apprenticeship required?

An apprenticeship is the common pathway because it combines formal training with supervised workplace experience.

### Is electrician a good career in Australia?

It can be a strong practical trade, especially for people who like hands-on technical work, safety procedures, and problem solving. Local demand, licensing, and training availability should be checked before deciding.
"""


def build_metadata(record: dict[str, Any]) -> dict[str, Any]:
    occupation_name = record["occupation"]["name"]
    country_name = record["country"]["name"]

    return {
        "title": f"How to Become an {occupation_name} in {country_name}",
        "description": (
            "Learn the Australian electrician career pathway, including typical duties, "
            "apprenticeship training, licensing checks, salary caveats, and demand signals."
        ),
        "tags": [
            "electrician australia",
            "how to become an electrician",
            "australian apprenticeships",
            "licensed trades",
            "career guide",
        ],
        "thumbnail_text": "Electrician Career in Australia",
    }


def slugify(value: str) -> str:
    normalized = value.strip().lower().replace("&", " and ")
    normalized = re.sub(r"[^a-z0-9]+", "-", normalized)
    return normalized.strip("-")


def describe_supported_records(data: dict[str, Any]) -> str:
    pairs: list[str] = []
    for country, occupations in data.items():
        for occupation in occupations:
            pairs.append(f"{occupation}/{country}")
    return ", ".join(sorted(pairs))

