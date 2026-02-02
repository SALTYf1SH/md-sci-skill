---
name: markdown-rhythm-refiner
description: >
  Post-process Markdown prose to improve readability through varied
  sentence and paragraph lengths. Removes filler phrases and unnecessary
  transitions while preserving all citations and semantic meaning.
metadata:
  short-description: Polish prose style and rhythm
---

# Markdown Rhythm Refiner

## When to Use
- After a chapter or section draft is complete.
- To improve prose flow and readability (removing "blocky" text).
- When content feels monotonous.

## When NOT to Use
- During initial brainstorming.
- For citation verification (use `markdown-sci-writer` for that).

## Core Principles

### 1. Preserve Citations & Syntax
- **Critical**: Every `[@key]` must remain attached to its original claim.
- Do not break `$$...$$` equations or `![...]` images.
- Do not alter Pandoc Crossref IDs `{#fig:id}`.

### 2. Vary Rhythm Stochastically
**Sentence length**: Mix short (5-12 words), medium (13-22 words), and long (23-35 words).
- *Bad*: 5 medium sentences in a row.
- *Good*: Short -> Long -> Medium -> Short.

**Paragraph length**:
- Short (2-3 sentences) for emphasis.
- Medium (4-5 sentences) for standard text.
- Long (6-8 sentences) for complex arguments.

### 3. Remove Academic Fillers
Eliminate or simplify:
- "in order to" → "to"
- "it is worth noting that" → (delete)
- "due to the fact that" → "because"
- "a large number of" → "many"
- "in spite of the fact that" → "although"
- "utilize" → "use"

### 4. Tighten Prose
- **Active Voice**: "The algorithm processes X" (better) vs "X is processed by the algorithm".
- **Transition Diet**: Remove "However," "Therefore," "Moreover," unless absolutely necessary for logic.
- **One Idea Per Paragraph**: Ensure the first sentence clearly states the topic.

## Processing Workflow

**Process one file or section at a time:**

1.  **Read**: Understand the argument flow.
2.  **Analyze**: Look for repetitive sentence structures or filler words.
3.  **Refine**:
    - Combine choppy sentences.
    - Split long, winding sentences.
    - Prune dead weight phrases.
4.  **Verify**:
    - [ ] Are all `[@citations]` still present?
    - [ ] Is the Markdown syntax valid?
    - [ ] Did the meaning change? (It shouldn't).

## Example

**Before**:
It is worth noting that the algorithm utilizes a greedy approach in order to optimize the cost function. However, this method, due to the fact that it is local, may potentially get stuck in local optima. This is shown in Figure 1.

**After**:
The algorithm uses a greedy approach to optimize the cost function. Because this method is local, it can get stuck in local optima (Figure 1).
