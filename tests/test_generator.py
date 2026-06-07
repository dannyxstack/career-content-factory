from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from pipelines.career_content_factory.generator import generate_content, write_artifacts
from pipelines.career_content_factory.mvp import generate_mvp_workflow, write_mvp_artifacts
from pipelines.career_content_factory.seeds import get_country, get_occupation


class GenerationTests(unittest.TestCase):
    def test_seed_lookup_supports_target_countries(self) -> None:
        self.assertEqual(get_country("AU").country_name, "Australia")
        self.assertEqual(get_country("ca").country_name, "Canada")
        self.assertEqual(get_occupation("software-developer").occupation_name, "Software Developer")

    def test_generate_content_includes_country_and_occupation(self) -> None:
        artifacts = generate_content("UK", "electrician")

        self.assertIn("Electrician", artifacts.article_markdown)
        self.assertIn("United Kingdom", artifacts.article_markdown)
        self.assertIn("Research Brief", artifacts.research_brief_markdown)
        self.assertIn("Short Video Script", artifacts.video_script_markdown)

        voice_manifest = json.loads(artifacts.voice_manifest_json)
        self.assertEqual(voice_manifest["locale"], "en-GB")

    def test_write_artifacts_creates_expected_files(self) -> None:
        artifacts = generate_content("US", "nurse")

        with tempfile.TemporaryDirectory() as directory:
            target = write_artifacts(artifacts, "US", "nurse", Path(directory))

            self.assertTrue((target / "article.md").exists())
            self.assertTrue((target / "research_brief.md").exists())
            self.assertTrue((target / "video_script.md").exists())
            self.assertTrue((target / "voice_manifest.json").exists())
            self.assertTrue((target / "video_manifest.json").exists())

    def test_mvp_workflow_creates_required_outputs(self) -> None:
        artifacts = generate_mvp_workflow(occupation="electrician", country="australia")

        self.assertEqual(artifacts.research_json["research_status"], "local_mock")
        self.assertEqual(artifacts.research_json["country"]["name"], "Australia")
        self.assertIn("Long YouTube Script", artifacts.youtube_script_markdown)
        self.assertIn("Short TikTok/Reels Script", artifacts.short_script_markdown)
        self.assertIn("How to Become an Electrician in Australia", artifacts.article_markdown)
        self.assertIn("thumbnail_text", artifacts.metadata_json)

    def test_write_mvp_artifacts_creates_expected_files(self) -> None:
        artifacts = generate_mvp_workflow(occupation="electrician", country="australia")

        with tempfile.TemporaryDirectory() as directory:
            target = write_mvp_artifacts(artifacts, "electrician", "australia", Path(directory))

            self.assertTrue((target / "research.json").exists())
            self.assertTrue((target / "youtube_script.md").exists())
            self.assertTrue((target / "short_script.md").exists())
            self.assertTrue((target / "article.md").exists())
            self.assertTrue((target / "metadata.json").exists())

    def test_mysql_schema_contains_requested_tables(self) -> None:
        schema = Path("packages/db/schema.sql").read_text(encoding="utf-8")

        for table_name in [
            "countries",
            "occupations",
            "occupation_country_profiles",
            "content_outputs",
            "sources",
            "generation_jobs",
        ]:
            self.assertIn(f"CREATE TABLE IF NOT EXISTS {table_name}", schema)

        self.assertIn("work_intensity varchar(128)", schema)
        self.assertIn("suitable_for json", schema)


if __name__ == "__main__":
    unittest.main()
