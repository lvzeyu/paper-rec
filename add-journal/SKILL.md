---
name: add-journal
description: Validate and add a new journal to the tracking configuration. Use when the user says "add journal", "添加期刊", or asks to track a new journal.
---

# Add Journal — 添加期刊

When the user says "add journal", "添加期刊", or asks to track a new journal, execute this workflow.

## Input

The user provides:
- Journal name (required)
- ISSN (optional — help find it if not provided)

## Step 1: Resolve ISSN

If ISSN not provided, search CrossRef:

```bash
curl -s "https://api.crossref.org/journals?query={URL-encoded-journal-name}&rows=5"
```

Present matching journals (name, ISSN, publisher) and ask the user to confirm which one.

## Step 2: Validate Journal

```bash
curl -s "https://api.crossref.org/journals/{ISSN}"
```

If not found, tell the user the ISSN is invalid.

## Step 3: Check Abstract Availability

```bash
curl -s "https://api.crossref.org/journals/{ISSN}/works?rows=3&sort=published&order=desc"
```

Check if the returned articles have `abstract` fields.

- **If 0 of 3 have abstracts**: Warn — "This journal has no abstracts in CrossRef. The workflow relies on abstracts for analysis. Continue anyway?"
- **Otherwise**: Show how many have abstracts.

## Step 4: Confirm

Show: journal name, publisher, ISSN, abstract availability. Ask user to confirm.

## Step 5: Update Config

Read `~/.claude/skills/paper-rec/config.yaml`.

Append to `journals` list:

```yaml
  - name: {full_journal_name}
    full_name: {full_journal_name}
    issn: "{ISSN}"
```

Write the updated config back.

## Step 6: Confirm

Tell the user: "Added {journal_name} (ISSN: {ISSN}). Next /paper-grab will fetch articles from it."
