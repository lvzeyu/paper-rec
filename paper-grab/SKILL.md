---
name: paper-grab
description: Use when the user says "paper grab", "paper-grab", "抓论文", or asks to fetch/grab latest journal articles. Fetches and saves latest articles from tracked journals and scholars as Obsidian notes. This is a fetch-only command — use /paper-brief for analysis.
---

# Paper Grab — 抓论文

When the user says "paper grab", "paper-grab", "抓论文", or asks to fetch latest papers, execute this workflow.

## Step 1: Read Configuration

Read: `~/.claude/skills/paper-rec/config.yaml`

Extract: `vault_path`, `papers_dir`, `daily_dir`, `fetch_rows`, the `journals` list, and the `scholars` list.

**If config.yaml does not exist**, tell the user: "Please copy `config.example.yaml` to `config.yaml` and set your `vault_path` first."

## Step 2: Fetch Papers

Run the fetch script:

```bash
python ~/.claude/skills/paper-rec/paper-grab/scripts/fetch_papers.py --config ~/.claude/skills/paper-rec/config.yaml
```

The script outputs a JSON array to stdout. It fetches from all configured journals and scholars, deduplicates by DOI, and outputs unified results. Scholar papers include a `scholar` field.

**If the script fails**, show the error and stop.

## Step 3: Check for Duplicates

Scan all `.md` files under `{vault_path}/{papers_dir}/` recursively. For each file, read the YAML frontmatter and extract the `doi` field. Collect all DOIs into a set of **existing DOIs**.

Remove papers from the fetched list if their DOI already exists in the set.

## Step 4: Save Individual Paper Notes

For EVERY new paper, create an individual note in English at:

- Journal papers: `{vault_path}/{papers_dir}/{journal full_name}/{YYYY-Q#}/{sanitized_title}.md`
- Scholar papers: `{vault_path}/{papers_dir}/{scholar name}/{YYYY-Q#}/{sanitized_title}.md`

Quarter mapping: Jan-Mar = Q1, Apr-Jun = Q2, Jul-Sep = Q3, Oct-Dec = Q4

**Filename sanitization**: Replace `: ? / \ * " < > |` with `-`. Truncate to 100 characters max.

Create directories if they don't exist.

### Individual Paper Note Template

```markdown
---
title: "{title}"
authors: [{authors}]
journal: {journal full_name}
date: {date}
doi: "https://doi.org/{doi}"
volume: "{volume}"
issue: "{issue}"
---

## Abstract
{original English abstract, no translation}
```

Skip papers with no title or no abstract.

## Step 5: Report to User

Tell the user:
- How many new papers saved (and how many skipped as duplicates)
- Which journals and scholars were fetched
- Remind them they can run `/paper-brief` to get analysis
