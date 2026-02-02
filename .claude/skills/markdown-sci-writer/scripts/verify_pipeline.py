#!/usr/bin/env python3
"""
Verify SCI-MD Pipeline
----------------------
This script performs a "Smoke Test" of the Markdown-to-Word workflow.
It:
1. Bootstraps a temporary test project.
2. Creates a dummy Markdown chapter with citations and equations.
3. Compiles the project using compile_document.py.
4. Verifies the output DOCX exists.

Usage:
    python verify_pipeline.py
"""

import subprocess
import shutil
import sys
from pathlib import Path

def main():
    # Setup Paths
    script_dir = Path(__file__).resolve().parent
    root_skill_dir = script_dir.parent
    
    bootstrap_script = script_dir / "bootstrap_sci_project.py"
    compile_script = script_dir / "compile_document.py"
    
    test_dir = script_dir.parent.parent.parent.parent / "verify_output" # e:\md-sci-skill\verify_output
    
    print(f"--- Starting SCI-MD Pipeline Verification ---")
    print(f"Test Directory: {test_dir}")

    # 1. Clean previous run
    if test_dir.exists():
        shutil.rmtree(test_dir)
    test_dir.mkdir(parents=True)

    # 2. Run Bootstrap
    print("\n[1/3] Bootstrapping Project...")
    cmd_bootstrap = [
        sys.executable, str(bootstrap_script),
        "--topic", "Verification Project",
        "--out", str(test_dir)
    ]
    ret = subprocess.run(cmd_bootstrap, capture_output=True, text=True)
    if ret.returncode != 0:
        print("❌ Bootstrap Failed!")
        print(ret.stderr)
        return 1
    print("✅ Bootstrap Successful.")

    # 3. Create Dummy Content
    print("\n[2/3] Creating Dummy Content...")
    content_md = test_dir / "contents" / "01-verify.md"
    markdown_text = """# Verification Chapter

This is a generated test file to verify Pandoc compilation.

## Citations
Here is a test citation [@test].

## Equations
A simple equation:
$$
E = mc^2
$$ {#eq:energy}

## Figures
A placeholder figure:
![Placeholder](https://via.placeholder.com/150){#fig:placeholder}

References: [@fig:placeholder], and Eq. [@eq:energy].
"""
    content_md.write_text(markdown_text, encoding="utf-8")
    print("✅ Dummy content created.")

    # 4. Run Compile
    print("\n[3/3] Compiling Document...")
    cmd_compile = [
        sys.executable, str(compile_script),
        "--project-dir", str(test_dir)
    ]
    
    ret = subprocess.run(cmd_compile, capture_output=True, text=True)
    
    # 5. Verify Output
    output_docx = test_dir / "output.docx"
    
    if ret.returncode == 0 and output_docx.exists():
        print(f"\n✅✅✅ VERIFICATION SUCCESSFUL! ✅✅✅")
        print(f"Output generated at: {output_docx}")
        print(f"You can open this file to check formatting.")
    else:
        print(f"\n❌ Compilation Failed!")
        print("STDOUT:", ret.stdout)
        print("STDERR:", ret.stderr)
        return 1

    return 0

if __name__ == "__main__":
    sys.exit(main())
