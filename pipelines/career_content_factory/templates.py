from __future__ import annotations

import re
from pathlib import Path
from typing import Mapping


REPO_ROOT = Path(__file__).resolve().parents[2]
PROMPT_DIR = REPO_ROOT / "prompts"
TOKEN_RE = re.compile(r"{{\s*([a-zA-Z0-9_]+)\s*}}")


def render_template(template_name: str, context: Mapping[str, str]) -> str:
    template_path = PROMPT_DIR / template_name
    template = template_path.read_text(encoding="utf-8")

    def replace(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in context:
            raise KeyError(f"Missing template value: {key}")
        return context[key]

    return TOKEN_RE.sub(replace, template)

