#!/usr/bin/env python3
"""Visual Prompt Engine (v2.0) — Zero-dependency CLI for search, listing, info, and validation."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
EXPECTED_PILLARS = [
    "01-shots",
    "02-angles",
    "03-camera-lens",
    "04-composition",
    "05-lighting",
    "06-color-grading",
    "07-motion-video",
    "08-audio-soundscape",
    "09-art-direction",
    "10-styles-mediums",
    "11-typography-graphics",
    "12-ui-ux-digital",
    "13-ad-domains",
    "14-creative-problem-solving",
    "15-consistency-continuity",
]
EXPECTED_MODES = [
    "01-problem-to-concept.md",
    "02-text-to-image.md",
    "03-image-to-image.md",
    "04-text-to-video.md",
    "05-image-to-video.md",
    "06-start-end-frame.md",
    "07-video-to-video.md",
    "08-reverse-engineer.md",
    "09-prompt-optimizer.md",
    "10-storyboard-sequence.md",
]
REQUIRED_FILES = [
    "SKILL.md",
    "version.json",
    "TERM_SCHEMA.md",
    "library/INDEX.md",
    "rules/compatibility.md",
    "rules/prompt-grammar.md",
    "rules/optical-translation-dict.md",
    "adapters/universal.md",
    "adapters/platform-adapters.md",
]


def load_version() -> dict:
    vf = SKILL_ROOT / "version.json"
    if not vf.exists():
        return {"version": "unknown"}
    return json.loads(vf.read_text(encoding="utf-8"))


def iter_knowledge_files() -> list[Path]:
    files: list[Path] = []
    for folder in ("library", "modes", "rules", "adapters", "custom"):
        root = SKILL_ROOT / folder
        if root.exists():
            files.extend(sorted(root.rglob("*.md")))
    return files


def cmd_validate(_args: argparse.Namespace) -> int:
    errors: list[str] = []

    # 1. Check required files
    for rel in REQUIRED_FILES:
        if not (SKILL_ROOT / rel).is_file():
            errors.append(f"Missing required file: {rel}")

    # 2. Check SKILL.md frontmatter
    skill_md = SKILL_ROOT / "SKILL.md"
    if skill_md.is_file():
        text = skill_md.read_text(encoding="utf-8")
        if not text.startswith("---\n") and not text.startswith("---\r\n"):
            errors.append("SKILL.md must start with YAML frontmatter (---)")
        if not re.search(r"^name:\s*visual-prompt-engine\s*$", text, re.MULTILINE):
            errors.append("SKILL.md frontmatter missing 'name: visual-prompt-engine'")
        if not re.search(r"^description:\s*.+", text, re.MULTILINE):
            errors.append("SKILL.md frontmatter missing 'description:'")

        # Verify all backticked relative markdown paths mentioned in SKILL.md exist
        for match in re.findall(r"`((?:modes|library|rules|adapters)/[A-Za-z0-9_./-]+\.md)`", text):
            if not (SKILL_ROOT / match).is_file():
                errors.append(f"SKILL.md references missing file: {match}")

    # 3. Check all 15 pillars exist and contain at least one markdown file
    for pillar in EXPECTED_PILLARS:
        pdir = SKILL_ROOT / "library" / pillar
        if not pdir.is_dir():
            errors.append(f"Missing library pillar directory: library/{pillar}")
            continue
        md_files = list(pdir.glob("*.md"))
        if not md_files:
            errors.append(f"Library pillar has no markdown files: library/{pillar}")
        for md in md_files:
            content = md.read_text(encoding="utf-8")
            if len(content.strip()) < 400:
                errors.append(f"Library file appears too thin (<400 chars): library/{pillar}/{md.name}")

    # 4. Check all 10 modes exist
    for mode in EXPECTED_MODES:
        if not (SKILL_ROOT / "modes" / mode).is_file():
            errors.append(f"Missing mode playbook: modes/{mode}")

    # 5. Check version.json valid JSON with semver
    try:
        vdata = load_version()
        if not re.match(r"^\d+\.\d+\.\d+$", str(vdata.get("version", ""))):
            errors.append(f"Invalid semver in version.json: {vdata.get('version')}")
    except Exception as exc:
        errors.append(f"Invalid version.json: {exc}")

    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    all_files = iter_knowledge_files()
    print(
        f"VALIDATION PASSED: v{load_version()['version']} | "
        f"{len(EXPECTED_PILLARS)} pillars | {len(EXPECTED_MODES)} modes | "
        f"{len(all_files)} knowledge files checked."
    )
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    query = args.query.lower()
    hits = 0
    for path in iter_knowledge_files():
        rel = path.relative_to(SKILL_ROOT).as_posix()
        lines = path.read_text(encoding="utf-8").splitlines()
        for idx, line in enumerate(lines, start=1):
            if query in line.lower():
                snippet = line.strip()
                if len(snippet) > 120:
                    snippet = snippet[:117] + "..."
                print(f"{rel}:{idx}: {snippet}")
                hits += 1
                if hits >= args.limit:
                    print(f"... (stopped at limit={args.limit}; pass --limit to see more)")
                    return 0
    if hits == 0:
        print(f"No matches found for '{args.query}'. Consider capturing this as a new Term Card in custom/.")
    else:
        print(f"\nFound {hits} match(es) for '{args.query}'.")
    return 0


def cmd_list(_args: argparse.Namespace) -> int:
    print(f"Visual Prompt Engine v{load_version().get('version')} — Taxonomy & Modes\n")
    print("Library Pillars (15):")
    for pillar in EXPECTED_PILLARS:
        pdir = SKILL_ROOT / "library" / pillar
        files = sorted(f.name for f in pdir.glob("*.md")) if pdir.is_dir() else []
        print(f"  - {pillar}: {', '.join(files)}")
    print("\nModes (10):")
    for mode in EXPECTED_MODES:
        print(f"  - modes/{mode}")
    custom_dir = SKILL_ROOT / "custom"
    custom_files = [f.name for f in sorted(custom_dir.glob("*.md")) if f.name != "README.md"] if custom_dir.is_dir() else []
    print(f"\nCustom User Terms ({len(custom_files)}): {', '.join(custom_files) if custom_files else 'none yet'}")
    return 0


def cmd_info(_args: argparse.Namespace) -> int:
    vdata = load_version()
    all_files = iter_knowledge_files()
    total_kb = sum(f.stat().st_size for f in all_files) / 1024.0
    print(f"Name:       {vdata.get('name', 'visual-prompt-engine')}")
    print(f"Version:    v{vdata.get('version', 'unknown')} (schema v{vdata.get('schema_version', '?')})")
    print(f"Updated:    {vdata.get('updated_at', 'unknown')}")
    print(f"Repository: https://github.com/{vdata.get('repository', 'Masethung-Creative/Visual-Prompt-Engine')}")
    print(f"Library:    {len(EXPECTED_PILLARS)} pillars, {len(EXPECTED_MODES)} modes, {len(all_files)} files ({total_kb:.1f} KB)")
    print("Update cmd: install.ps1 -Agent antigravity -Update  |  ./install.sh --agent antigravity --update")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Visual Prompt Engine CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("validate", help="Validate skill structure, manifests, pillars, modes, and links")
    p_search = sub.add_parser("search", help="Search visual terms across all 15 pillars, modes, rules, and custom/")
    p_search.add_argument("query", help="Keyword or visual concept to search (e.g. 'choker', 'bento', 'dolly')")
    p_search.add_argument("--limit", type=int, default=25, help="Max results to display (default: 25)")
    sub.add_parser("list", help="List all 15 pillars, 10 modes, and custom user files")
    sub.add_parser("info", help="Show installed version, stats, and update command")

    args = parser.parse_args()
    handlers = {
        "validate": cmd_validate,
        "search": cmd_search,
        "list": cmd_list,
        "info": cmd_info,
    }
    return handlers[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
