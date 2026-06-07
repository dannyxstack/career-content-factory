from __future__ import annotations

from .models import Country, Occupation
from .templates import render_template


def create_article(country: Country, occupation: Occupation, research_brief: str) -> str:
    article_prompt = render_template(
        "article.md",
        {
            "country_name": country.country_name,
            "occupation_name": occupation.occupation_name,
            "locale": country.locale,
            "research_brief": research_brief,
        },
    )
    return (
        f"# How to Become a {occupation.occupation_name} in {country.country_name}\n\n"
        f"<!-- Source prompt used by automation:\n{article_prompt}\n-->\n\n"
        f"## Overview\n\n"
        f"{occupation.occupation_name}s help employers and communities by performing work in the "
        f"{occupation.soc_family} field. In {country.country_name}, career content should use "
        f"{country.locale} conventions and cite local sources before publication.\n\n"
        f"## Typical Duties\n\n"
        f"- {occupation.canonical_tasks.replace('; ', chr(10) + '- ')}\n\n"
        f"## Skills Employers Look For\n\n"
        f"- Technical competence for {occupation.default_skill_level} roles.\n"
        f"- Communication, documentation, and problem solving.\n"
        f"- Awareness of country-specific rules and workplace expectations.\n\n"
        f"## Education, Training, and Licensing\n\n"
        f"Check local training pathways, recognition rules, and licensing requirements before publishing. "
        f"Start with {country.source_hint} and relevant professional bodies.\n\n"
        f"## Salary and Job Outlook\n\n"
        f"Salary data should be verified in {country.currency}. Avoid publishing exact figures until "
        f"official sources have been checked.\n\n"
        f"## How to Get Started\n\n"
        f"1. Review entry pathways in {country.country_name}.\n"
        f"2. Compare job ads using terms such as {country.career_terms}.\n"
        f"3. Build evidence of skills through study, projects, placement, or supervised work.\n\n"
        f"## FAQ\n\n"
        f"### Is {occupation.occupation_name} regulated in {country.country_name}?\n\n"
        f"It depends on the occupation and region. Confirm requirements with official sources.\n"
    )


def create_video_script(country: Country, occupation: Occupation, article_markdown: str) -> str:
    summary = article_markdown.split("## Overview", maxsplit=1)[-1][:600].strip()
    video_prompt = render_template(
        "video_script.md",
        {
            "country_name": country.country_name,
            "occupation_name": occupation.occupation_name,
            "article_summary": summary,
        },
    )
    return (
        f"# Short Video Script: {occupation.occupation_name} in {country.country_name}\n\n"
        f"<!-- Source prompt used by automation:\n{video_prompt}\n-->\n\n"
        f"## Hook\n\n"
        f"Thinking about becoming a {occupation.occupation_name} in {country.country_name}? "
        f"Here is what to check first.\n\n"
        f"## Beats\n\n"
        f"1. Learn the day-to-day work: {occupation.canonical_tasks}.\n"
        f"2. Check training or licensing rules for your region.\n"
        f"3. Verify salary and demand using {country.source_hint}.\n\n"
        f"## Caption Ideas\n\n"
        f"- {occupation.occupation_name} career path\n"
        f"- Check local requirements\n"
        f"- Verify salary in {country.currency}\n"
    )

