---
name: paper-brief
description: Use when the user says "paper brief", "paper-brief", "论文简报", or asks to analyze/review fetched papers. Reads saved paper notes, ranks by research interest relevance, and generates a daily brief with analysis.
---

# Paper Brief — 论文简报

When the user says "paper brief", "paper-brief", "论文简报", or asks to analyze fetched papers, execute this workflow.

## Step 1: Read Configuration

Read: `~/.claude/skills/paper-rec/config.yaml`

Extract: `vault_path`, `papers_dir`, `daily_dir`, `language`, `research_interests`.

**If config.yaml does not exist**, tell the user: "Please copy `config.example.yaml` to `config.yaml` and set your `vault_path` first."

## Step 2: Check Research Interests

Read the `research_interests` field from config.yaml.

**If empty or still the placeholder text**, tell the user: "Please fill in your `research_interests` in `~/.claude/skills/paper-rec/config.yaml` first."

## Step 3: Find Unanalyzed Papers

Scan all `.md` files under `{vault_path}/{papers_dir}/` recursively. Read each paper's frontmatter and abstract.

Then check `{vault_path}/{daily_dir}/` for existing daily briefs. Extract DOIs that have already been analyzed from those files.

Collect papers that have NOT been analyzed yet.

**If no unanalyzed papers**, tell the user: "No new papers to analyze. Run `/paper-grab` first to fetch new articles."

## Step 4: Sort and Classify

Read the research interests and all unanalyzed paper abstracts.

**Sort all papers by relevance to the user's research interests.**

**Classify each paper into two groups:**

1. **Relevant** — the paper's topic has meaningful overlap with the user's research interests
2. **Other** — interesting but not directly related

## Step 5: Generate Daily Brief

Create `{vault_path}/{daily_dir}/YYYY-MM-DD.md` using today's date.

Respect the `language` setting: if `zh`, write all generated text in Chinese (translate abstracts too). If `en`, write in English.

### Brief Template

```markdown
---
date: {today}
type: paper-brief
---

# {today} Paper Brief

## Overview
{3-5 sentences summarizing the overall themes and trends across all papers}

## Relevant Papers

{For each RELEVANT paper:}

### [[{title}]]
- **Journal**: {journal} | Vol.{volume} Issue.{issue}
- **Authors**: {authors}
- **Date**: {date}
- **DOI**: [{doi}]({url})

**Abstract**: {abstract, translated if language is zh}

**Analysis**:
- **Research Question**: {What question does this paper address?}
- **Key Argument**: {Main argument or finding, 2-3 sentences}
- **Method**: {Research methodology inferred from abstract}
- **Relevance to My Research**: {How this connects to the user's research interests, 2-3 sentences}

---

## Other Papers

{For each OTHER paper:}

### {title}
- **Journal**: {journal} | **Authors**: {authors} | **Date**: {date}
- **DOI**: [{doi}]({url})
- **Summary**: {One sentence summarizing what this paper is about}
```

## Step 6: Report to User

Tell the user:
- Total papers analyzed
- How many classified as relevant vs other
- The path to the generated brief
