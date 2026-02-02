#!/usr/bin/env python3
"""
Search and Fetch arXiv Papers
-----------------------------
Wrapper around arxiv_registry.py to simplify the "Search -> Add to Bib" workflow.

Usage:
    python search_arxiv.py "search query" [--limit 5] [--add-to references/My Library.bib]

Example:
    python search_arxiv.py "LLM Agents" --add-to "references/My Library.bib"
"""

import argparse
import subprocess
import sys
import json
import re
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Search arXiv and optionally add to BibTeX.")
    parser.add_argument("query", help="Search query (e.g., 'machine learning').")
    parser.add_argument("--limit", type=int, default=5, help="Max results to fetch (default: 5).")
    parser.add_argument("--add-to", help="Path to .bib file to append results to.")
    parser.add_argument("--project-dir", default=".", help="Project root (where notes/registry.db lives).")
    
    args = parser.parse_args()
    
    script_dir = Path(__file__).resolve().parent
    registry_script = script_dir / "arxiv_registry.py"
    
    project_dir = Path(args.project_dir).resolve()
    
    # 1. Run Search
    print(f"Searching arXiv for: '{args.query}'...")
    cmd_search = [
        sys.executable, str(registry_script),
        "--project-dir", str(project_dir),
        "search",
        args.query,
        "--max-results", str(args.limit),
        "--print", str(args.limit)
    ]
    
    # Capture output to find search_id
    ret = subprocess.run(cmd_search, capture_output=True, text=True)
    if ret.returncode != 0:
        print("❌ Search Failed")
        print(ret.stderr)
        return 1
    
    print(ret.stdout)
    
    # Extract search_id
    # Output format: "Search stored: search_id=123 results=..."
    match = re.search(r"search_id=(\d+)", ret.stdout)
    if not match:
        print("⚠️ Could not parse search_id from output.")
        return 1
    
    search_id = match.group(1)
    
    # 2. Export to BibTeX (if requested)
    if args.add_to:
        bib_path = Path(args.add_to).resolve()
        print(f"Fetching BibTeX for search_id={search_id} into {bib_path}...")
        
        cmd_export = [
            sys.executable, str(registry_script),
            "--project-dir", str(project_dir),
            "export-bibtex",
            "--search-id", search_id,
            "--out-bib", str(bib_path)
        ]
        
        ret_export = subprocess.run(cmd_export, capture_output=True, text=True)
        if ret_export.returncode != 0:
            print("❌ BibTeX Export Failed")
            print(ret_export.stderr)
            return 1
            
        print(ret_export.stdout)
        print(f"papers added to {bib_path}")

    return 0

if __name__ == "__main__":
    sys.exit(main())
