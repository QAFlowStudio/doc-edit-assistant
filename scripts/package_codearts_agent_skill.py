#!/usr/bin/env python3
"""Build a Huawei CodeArts Agent-compatible Skill ZIP."""
from argparse import ArgumentParser
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_ROOT = "prd-design-assistant"
INCLUDE = (
    "SKILL.md",
    "requirements-export.txt",
    "scripts/export_prd.py",
    "scripts/generate_word_template.py",
    "scripts/generate_word_internet_template.py",
)


def package_files():
    files = [ROOT / item for item in INCLUDE]
    for folder in ("references", "templates"):
        files.extend(sorted((ROOT / folder).glob("*.md")))
    missing = [str(path.relative_to(ROOT)) for path in files if not path.is_file()]
    if missing:
        raise FileNotFoundError(f"Missing Skill package files: {missing}")
    return sorted(set(files), key=lambda path: path.relative_to(ROOT).as_posix())


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist" / "prd-design-assistant-codearts-agent.zip")
    parser.add_argument("--max-size-mb", type=float, default=5.0)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    files = package_files()
    with ZipFile(args.output, "w", compression=ZIP_DEFLATED) as archive:
        for path in files:
            relative = path.relative_to(ROOT).as_posix()
            archive.write(path, f"{PACKAGE_ROOT}/{relative}")
    size = args.output.stat().st_size
    limit = int(args.max_size_mb * 1024 * 1024)
    if size > limit:
        args.output.unlink(missing_ok=True)
        raise SystemExit(f"Package exceeds CodeArts Agent {args.max_size_mb:g} MB import limit: {size} bytes")
    print(f"Created {args.output} ({len(files)} files, {size} bytes)")
    print("Import in CodeArts Agent IDE via Settings > Skills and Rules > Import.")


if __name__ == "__main__":
    main()
