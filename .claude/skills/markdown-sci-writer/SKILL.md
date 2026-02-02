---
name: markdown-sci-writer
description: >
  Write Academic/Scientific papers using Markdown, Pandoc, and verifying citations.
  Designed for Word (.docx) output using the SCI-MD workflow.
compatibility: >
  Python 3.8+ for scripts. Pandoc + Pandoc-Crossref required.
  Zotero (Better BibTeX) recommended for library management.
metadata:
  short-description: Scientific Markdown -> Word workflow with verified citations
---

# Scientific Markdown Workflow (SCI-MD)

## When to Use
- Academic papers, thesis chapters, or review articles.
- Output requirement offers .docx (Word).
- Markdown-first preference with strict citation management.

## Inputs
- Topic description
- Existing `references.bib` (Better BibTeX export) [Optional but recommended]
- Target Template (defaulting to `cumtb-phd-thesis.docx` style)

## Outputs
- `contents/*.md` (Chapter files)
- `output.docx` (Compiled document)
- `plan/*.md` and `issues/*.csv`
- `_pandoc.yaml` and support files (`_metadata.yaml`, `_styles/`)

---

## Gated Workflow

> **Tip**: Run `python3 .codex/skills/markdown-sci-writer/scripts/<script>.py --help`

### Upstream Dependencies (The Research Ecosystem)
This skill is part of a larger research pipeline. It consumes outputs from:
1.  **`research-architect`**: Provides the `plan/protocol.md` (Theory/Scope).
2.  **`deep-learning-engineer`**: Provides technical implementation details.
3.  **`data-storyteller`**: Provides `assets/results/` (Figures & Tables).

**If you lack these inputs, consider switching skills to generate them first.**

### Non-Negotiable Rules
1.  **No prose without a ticket**: Do not write content in `contents/` until listed in `issues.csv`.
2.  **Citation Verification**: referencing a key in Markdown `[@key]` requires that key to exist in `references/My Library.bib`.
3.  **Strict Formatting**:
    - Figures: `![Caption](path){#fig:key}`
    - Tables: `|...|` followed by `: Caption {#tbl:key}`
    - Equations: `$$...$$ {#eq:key}`
    - Cross-refs: `[@fig:key]`, `[@tbl:key]`, `[@eq:key]`
    - **Multiple Citations**: MUST use semicolons: `[@key1; @key2]`. Comma separation is INVALID.
4.  **Bibliography Protection (CRITICAL)**:
    - **NEVER** use the `Write` tool on `references/My Library.bib`. This will delete existing entries.
    - To add papers: Use `python3 scripts/search_arxiv.py "Query" --add-to "references/My Library.bib"`.
    - To fix typos: Use `replace_file_content` to edit specific lines only.

### Gate 0: Project Kickoff & Planning
1.  **Scaffold**:
    ```bash
    python3 .codex/skills/markdown-sci-writer/scripts/bootstrap_sci_project.py --topic "<topic>" --stage kickoff
    ```
    This creates `contents/`, `plan/`, and copies `_pandoc.yaml` assets.
2.  **Draft Plan**:
    - Analyze the topic.
    - Create `plan/<date>-plan.md`.
    - Propose: Title, Abstract, Chapter Outline (h1 headers).
3.  **Wait for Approval**.

### Gate 1: Issues Contracts
1.  **Generate Issues**:
    ```bash
    python3 .codex/skills/markdown-sci-writer/scripts/bootstrap_sci_project.py --topic "<topic>" --stage issues
    ```
2.  **Validate**:
    ```bash
    python3 .codex/skills/markdown-sci-writer/scripts/validate_sci_issues.py issues/<date>-issues.csv
    ```
3.  **Wait for Approval**.

### Phase 2: Execution (Research -> Write -> Verify)

**The Agent MUST perform the following loop for each OPEN issue:**

1.  **Select Issue**: Pick the highest priority `TODO` item from `issues.csv`.
2.  **Research (If needed)**:
    - If `Target_Citations` > 0 and you lack sources:
        - Use `search_arxiv.py` to find and add papers automatically:
          ```bash
          python3 scripts/search_arxiv.py "Query" --add-to "references/My Library.bib"
          ```
        - Alternatively use `browser_tool` for general web search.
        - **Critical**: You MUST add the BibTeX for any new paper to `references/My Library.bib`.
3.  **Drafting**:
    - Create/Edit `contents/chapXX-<slug>.md`.
    - **Style Rules (ACADEMIC STANDARD)**:
        - **Paragraph Length**: MUST be at least 5-7 sentences long (>100 words). Short paragraphs are unprofessional.
        - **NO BULLET POINTS**: Do not use lists/bullet points in the Results or Discussion sections. Use narrative prose.
        - **Flow Check**: Use connectors ("Furthermore", "Conversely", "Consequently") to link every sentence.
        - **Sentence-Per-Line**: End every sentence with a newline (for diffs), but ensuring the rendered flow is continuous.
        - **Citation Density**: Every claim must have a citation `[@key]`. Aim for ~2-3 citations per paragraph.
        - **No Fluff**: Write compactly. Avoid "In this section we will discuss...". using passive voice is allowed but active is preferred.
    - **Visuals**:
        - If the Issue requires a Visualization, create a placeholder image or mermaid diagram.
        - Use `![Caption](images/placeholder.png){#fig:key}`.
4.  **Verification**:
    - Check that every `[@key]` in your text exists in `references/My Library.bib`.
    - Run `python3 scripts/validate_sci_issues.py issues/<date>.csv` to check progress.
5.  **Commit**:
    - Update `issues.csv`: Set Status to `DONE`, fill `Verified_Citations` count.

### Phase 2.5: Refinement (Optional)
*   **Action**: Switch to the **`markdown-rhythm-refiner`** skill.
*   **Goal**: Polish prose, vary sentence rhythm, and remove fillers *before* marking the issue as fully complete.

### Phase 3: Compilation
1.  **Compile**:
    ```bash
    python3 .codex/skills/markdown-sci-writer/scripts/compile_document.py
    ```
    (Wraps pandoc)
2.  **Review**: Check `output.docx`.

---

## Technical Details

### File Structure
- `contents/`: Alphanumerically sorted chapters (e.g., `01-intro.md`, `02-lit-review.md`).
- `references/`: Contains `.bib` files.
- `images/`: Local figures.

### Pandoc Configuration
Controlled by `_pandoc.yaml`.
- References `_metadata.yaml` for crossref settings.
- References `_styles/` for CSL and Docx reference templates.
