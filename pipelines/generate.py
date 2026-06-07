from __future__ import annotations

import argparse
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from career_content_factory.mvp import generate_mvp_workflow, write_mvp_artifacts


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the local mock MVP content workflow.")
    parser.add_argument("--occupation", required=True, help="Occupation slug or name, for example electrician.")
    parser.add_argument("--country", required=True, help="Country slug or name, for example australia.")
    parser.add_argument("--output", default="generated", help="Directory for generated content artifacts.")
    parser.add_argument("--database-url", help="Override DATABASE_URL for this run.")
    parser.add_argument("--skip-db", action="store_true", help="Generate files without saving to MySQL.")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    artifacts = generate_mvp_workflow(occupation=args.occupation, country=args.country)
    target_dir = write_mvp_artifacts(
        artifacts=artifacts,
        occupation=args.occupation,
        country=args.country,
        output_dir=Path(args.output),
    )

    print(f"Generated MVP content in {target_dir}")
    print("Files:")
    print("- research.json")
    print("- youtube_script.md")
    print("- short_script.md")
    print("- article.md")
    print("- metadata.json")

    if args.skip_db:
        print("Database save skipped by --skip-db")
        return 0

    try:
        from packages.db.repository import save_mvp_generation
    except ModuleNotFoundError as error:
        missing = error.name or "database dependencies"
        print(
            f"Database save failed: missing Python package '{missing}'. "
            "Install dependencies with `pip install -e .` or `pip install -r apps/api/requirements.txt`.",
            file=sys.stderr,
        )
        return 1

    try:
        job_id = save_mvp_generation(
            artifacts=artifacts,
            output_dir=target_dir,
            database_url=args.database_url,
        )
    except Exception as error:
        print(f"Database save failed: {error}", file=sys.stderr)
        return 1

    print(f"Saved generated content to MySQL generation_jobs.id={job_id}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
