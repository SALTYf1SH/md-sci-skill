#!/usr/bin/env python3
"""Bootstrap a SCI-MD project (scaffold + plan/issues)."""

import argparse
import shutil
import sys
import datetime
from pathlib import Path

def slugify(value):
    """Simple slugify."""
    return value.lower().replace(" ", "-")

def now_timestamp():
    """Current timestamp."""
    return datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

def get_assets_dir():
    """Resolve assets directory relative to this script."""
    # scripts/bootstrap.py -> assets/ is at ../assets
    return Path(__file__).resolve().parent.parent / "assets"

def scaffold_project(topic: str, out_dir: Path):
    """Create project structure and copy assets."""
    assets_dir = get_assets_dir()
    
    # Create directories
    dirs = ["contents", "plan", "issues", "references", "images"]
    for d in dirs:
        (out_dir / d).mkdir(parents=True, exist_ok=True)
        print(f"Created/Verified directory: {d}")

    # Copy assets
    files_to_copy = ["_pandoc.yaml", "_metadata.yaml"]
    dirs_to_copy = ["_styles", "_extensions"]

    for f in files_to_copy:
        src = assets_dir / f
        dst = out_dir / f
        if not dst.exists() and src.exists():
            # Special handling for _pandoc.yaml to replace ${VAULT}
            if f == "_pandoc.yaml":
                content = src.read_text(encoding="utf-8")
                content = content.replace("${VAULT}", ".")
                dst.write_text(content, encoding="utf-8")
            else:
                shutil.copy(src, dst)
            print(f"Copied {f}")

    for d in dirs_to_copy:
        src = assets_dir / d
        dst = out_dir / d
        if src.exists():
            shutil.copytree(src, dst, dirs_exist_ok=True)
            print(f"Copied directory {d}")
    
    # Initialize BibTeX if not exists
    bib_file = out_dir / "references" / "My Library.bib"
    if not bib_file.exists():
        bib_file.touch()
        print("Created empty references/My Library.bib")

def create_plan(topic: str, out_dir: Path):
    """Create a draft plan."""
    ts = now_timestamp()
    slug = slugify(topic)
    filename = f"{ts}-{slug}-plan.md"
    plan_path = out_dir / "plan" / filename
    
    content = f"""# Plan: {topic}

**Date**: {ts}
**Status**: Draft

## 1. Goal
Write a scientific paper on: {topic}.

## 2. Proposed Structure
- [ ] Abstract
- [ ] Introduction
- [ ] Literature Review
- [ ] Methodology
- [ ] Results & Discussion
- [ ] Conclusion

## 3. Preliminary Strategy
*   Limit to 5000 words.
*   Target 20-30 citations.
*   Use standard SCI-MD formatting.

## 4. User Approval
- [ ] Approve Plan
"""
    plan_path.write_text(content, encoding="utf-8")
    print(f"Created plan: {plan_path}")

def create_issues(topic: str, out_dir: Path):
    """Create issues CSV from template."""
    assets_dir = get_assets_dir()
    template_csv = assets_dir / "issues.template.csv"
    
    if not template_csv.exists():
        print("Error: issues.template.csv not found in assets.")
        return 1

    ts = now_timestamp()
    slug = slugify(topic)
    filename = f"{ts}-{slug}-issues.csv"
    issues_path = out_dir / "issues" / filename
    
    shutil.copy(template_csv, issues_path)
    print(f"Created issues tracking file: {issues_path}")

def main():
    parser = argparse.ArgumentParser(description="Bootstrap SCI-MD project.")
    parser.add_argument("--topic", required=True, help="Paper topic.")
    parser.add_argument("--stage", choices=["kickoff", "issues"], default="kickoff", help="kickoff or issues.")
    parser.add_argument("--out", default=".", help="Output directory.")
    
    args = parser.parse_args()
    
    out_dir = Path(args.out).resolve()
    if not out_dir.exists():
        out_dir.mkdir(parents=True)

    if args.stage == "kickoff":
        scaffold_project(args.topic, out_dir)
        create_plan(args.topic, out_dir)
    elif args.stage == "issues":
        create_issues(args.topic, out_dir)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
