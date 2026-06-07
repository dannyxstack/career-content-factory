from __future__ import annotations

import argparse
from pathlib import Path

from .generator import generate_content, write_artifacts


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="career-content",
        description="Generate country-specific occupation content.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    generate = subparsers.add_parser("generate", help="Generate content for one occupation and country.")
    generate.add_argument("--country", required=True, help="Country code, for example AU, CA, US, UK, DE, FR.")
    generate.add_argument("--occupation", required=True, help="Occupation slug from data/seeds/occupations.csv.")
    generate.add_argument("--output", default="generated", help="Output directory for generated artifacts.")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "generate":
        artifacts = generate_content(args.country, args.occupation)
        target_dir = write_artifacts(artifacts, args.country, args.occupation, Path(args.output))
        print(f"Generated content in {target_dir}")
        return 0

    parser.error(f"Unknown command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

