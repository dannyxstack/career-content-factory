from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel, Field

from pipelines.career_content_factory.generator import generate_content


app = FastAPI(title="Career Content Factory API", version="0.1.0")


class GenerateRequest(BaseModel):
    country_code: str = Field(..., examples=["AU"])
    occupation_slug: str = Field(..., examples=["software-developer"])


class GenerateResponse(BaseModel):
    article_markdown: str
    research_brief_markdown: str
    video_script_markdown: str
    voice_manifest_json: str
    video_manifest_json: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/generate", response_model=GenerateResponse)
def generate(request: GenerateRequest) -> GenerateResponse:
    artifacts = generate_content(request.country_code, request.occupation_slug)
    return GenerateResponse(**artifacts.__dict__)

