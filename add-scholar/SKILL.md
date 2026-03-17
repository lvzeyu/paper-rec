---
name: add-scholar
description: Add a scholar to track their latest publications. Use when the user says "add scholar", "添加学者", "追踪学者", or asks to track a researcher's new papers.
---

# Add Scholar — 添加学者

When the user says "add scholar", "添加学者", "追踪学者", or asks to track a researcher, execute this workflow.

## Input

The user provides:
- Scholar name (required)
- ORCID (optional — help find it if not provided)

## Step 1: Find ORCID

If ORCID not provided, search CrossRef:

```bash
curl -s "https://api.crossref.org/works?query.author={scholar+name}&rows=10"
```

Look through results for entries where the author name matches AND has an ORCID field. If multiple ORCIDs found, verify by checking publications:

```bash
curl -s "https://api.crossref.org/works?filter=orcid:{candidate-orcid}&sort=published&order=desc&rows=5"
```

Present candidates with name, ORCID, recent paper titles, and institutions. Ask user to confirm.

**If no ORCID found**: Tell the user and ask if they have the ORCID from the scholar's website or Google Scholar profile.

## Step 2: Verify ORCID

```bash
curl -s "https://api.crossref.org/works?filter=orcid:{ORCID}&sort=published&order=desc&rows=5"
```

Show the 5 most recent papers. Ask: "Is this the right person?"

## Step 3: Update Config

Read `~/.claude/skills/paper-rec/config.yaml`.

Append to `scholars` list:

```yaml
  - name: {scholar_name}
    institution: {institution}
    orcid: "{ORCID}"
```

Write the updated config back.

## Step 4: Confirm

Tell the user: "Added {scholar_name} ({institution}, ORCID: {ORCID}). Next /paper-grab will fetch their latest papers."
