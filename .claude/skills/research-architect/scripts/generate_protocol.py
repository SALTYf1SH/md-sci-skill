#!/usr/bin/env python3
"""
Generate Research Protocol Template
-----------------------------------
Scaffolds a new research protocol file in the `plan/` directory.
"""

import argparse
import sys
import re
from datetime import datetime
from pathlib import Path

def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:50] or "protocol"

def main():
    parser = argparse.ArgumentParser(description="Generate a Research Protocol template.")
    parser.add_argument("--title", required=True, help="Working title of the project.")
    parser.add_argument("--project-dir", default=".", help="Root of the project.")
    
    args = parser.parse_args()
    
    project_dir = Path(args.project_dir).resolve()
    plan_dir = project_dir / "plan"
    plan_dir.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y-%m-%d")
    slug = slugify(args.title)
    filename = f"{timestamp}-{slug}-protocol.md"
    file_path = plan_dir / filename
    
    if file_path.exists():
        print(f"Error: File already exists: {file_path}")
        return 1
        
    template = f"""# Research Protocol: {args.title}
Date: {timestamp}
Status: DRAFT

## 1. Introduction
*What is the problem? Why does it matter?*
> [Fill in here]

## 2. Literature Gap
*How is this different from existing work like [Author, Year]?*
> [Fill in here]

## 3. Hypothesis
**H0 (Null)**: 
**H1 (Alternative)**: 

## 4. Methodology

### 4.1 Data
*   **Dataset Source**: 
*   **Preprocessing**: 
*   **Splits**: Train (%), Val (%), Test (%)

### 4.2 Model Architecture
*   **Input**: 
*   **Backbone**: 
*   **Output**: 
*   **Loss Function**: 

### 4.3 Training Strategy
*   **Optimizer**: 
*   **Learning Rate**: 
*   **Batch Size**: 
*   **Compute Budget**: 

## 5. Baselines
*List at least 2 strong baselines to compare against.*
1.  
2.  

## 6. Evaluation Metrics
*   **Primary Metric**: 
*   **Secondary Metrics**: 

## 7. Expected Outcomes
*What do you expect the results tables to look like?*

---
**Approvals**
- [ ] User Approved
- [ ] Research Architect Approved
"""

    with file_path.open("w", encoding="utf-8") as f:
        f.write(template)
        
    print(f"Created protocol template: {file_path}")
    print("Action: Open this file and conduct a Socratic dialogue with the User to fill it in.")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
