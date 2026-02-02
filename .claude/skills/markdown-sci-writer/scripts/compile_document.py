#!/usr/bin/env python3
"""Compile SCI-MD project using Pandoc."""

import subprocess
import sys
import argparse
from pathlib import Path

def get_markdown_files(contents_dir: Path):
    """Get sorted list of markdown files."""
    return sorted(list(contents_dir.glob("*.md")))

def compile_project(project_dir: Path, output_file: str):
    project_dir = project_dir.resolve()
    contents_dir = project_dir / "contents"
    pandoc_yaml = project_dir / "_pandoc.yaml"
    
    if not contents_dir.exists():
        print("Error: contents/ directory not found.")
        return 1
        
    if not pandoc_yaml.exists():
        print("Error: _pandoc.yaml not found.")
        return 1
        
    md_files = sorted(list(contents_dir.glob("*.md")))
    if not md_files:
        print("Error: No markdown files found in contents/.")
        return 1
        
    # Construct Pandoc command (relative to project_dir)
    cmd = [
        "pandoc",
        "--defaults=_pandoc.yaml",
        "-o", output_file
    ]
    
    # Append input files (relative to project_dir)
    cmd.extend([str(f.relative_to(project_dir)) for f in md_files])
    
    print(f"Running: {' '.join(cmd)} (cwd={project_dir})")
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=project_dir)
        if result.returncode == 0:
            print(f"Compilation successful: {project_dir / output_file}")
            return 0
        else:
            print("Compilation failed!")
            print(result.stderr)
            return result.returncode
    except FileNotFoundError:
        print("Error: pandoc not found in PATH.")
        return 1

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-dir", default=".", help="Project root directory.")
    parser.add_argument("--out", default="output.docx", help="Output filename.")
    args = parser.parse_args()
    
    return compile_project(Path(args.project_dir), args.out)

if __name__ == "__main__":
    sys.exit(main())
