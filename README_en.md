# Paper-Rec

[中文](README.md)

Claude Code skills for academic paper tracking. Automatically fetches latest papers from journals and scholars you follow via CrossRef, saves them as Obsidian notes, and generates daily briefs with research relevance analysis.

## Features

| Skill | Trigger | Description |
|-------|---------|-------------|
| **paper-grab** | `paper grab` / `抓论文` | Fetch latest papers and save as Obsidian notes |
| **paper-brief** | `paper brief` / `论文简报` | Analyze unread papers and generate daily brief |
| **add-journal** | `add journal` / `添加期刊` | Add a journal to track |
| **add-scholar** | `add scholar` / `添加学者` | Add a scholar to track (via ORCID) |

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Copy skills to Claude Code

```bash
cp -r paper-rec ~/.claude/skills/paper-rec
```

### 3. Configure

```bash
cd ~/.claude/skills/paper-rec
cp config.example.yaml config.yaml
```

Edit `config.yaml` — at minimum, set these two fields:

```yaml
# Absolute path to your Obsidian vault
vault_path: /path/to/your/obsidian/vault

# Your research interests (used for relevance ranking)
research_interests: |
  I study social stratification and inequality, with a focus on
  educational inequality and intergenerational mobility.
  Methodologically, I favor causal inference and panel data analysis.
```

### 4. Start using

In Claude Code, type:

- `paper grab` — fetch latest papers
- `paper brief` — generate analysis brief
- `add journal American Journal of Sociology` — add a journal
- `add scholar James Evans` — add a scholar

## Configuration Reference

| Field | Description | Default |
|-------|-------------|---------|
| `language` | Brief language `zh` / `en` | `en` |
| `vault_path` | Absolute path to Obsidian vault | (required) |
| `papers_dir` | Paper notes directory | `PaperRec/Papers` |
| `daily_dir` | Daily briefs directory | `PaperRec/Daily` |
| `fetch_rows` | Papers to fetch per source | `5` |
| `crossref_mailto` | Email for CrossRef polite pool (faster API) | `""` |
| `research_interests` | Description of your research interests | (recommended) |
| `journals` | List of tracked journals | `[]` |
| `scholars` | List of tracked scholars | `[]` |

## Output Structure

```
Your Obsidian Vault/
└── PaperRec/
    ├── Papers/
    │   ├── American Sociological Review/
    │   │   └── 2026-Q1/
    │   │       └── Living with Ghosts.md
    │   └── James A. Evans/
    │       └── 2026-Q1/
    │           └── AI tools expand scientists impact.md
    └── Daily/
        └── 2026-03-16.md
```

## Requirements

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) CLI
- Python 3.8+
- Obsidian vault (or any Markdown folder)
