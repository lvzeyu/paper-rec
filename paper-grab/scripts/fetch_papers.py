"""Fetch latest papers from journals and scholars via CrossRef API."""

import argparse
import json
import re
import sys
import time

import requests
import yaml


def strip_jats_xml(text: str) -> str:
    """Remove JATS XML tags from CrossRef abstract text, return plain text."""
    if not text:
        return ""
    # Remove <jats:title>...</jats:title> blocks entirely (e.g. "Abstract" header)
    text = re.sub(r"<jats:title>.*?</jats:title>", "", text)
    # Remove all remaining XML tags
    text = re.sub(r"<[^>]+>", "", text)
    return text.strip()


def parse_crossref_item(item: dict, journal_name: str) -> dict:
    """Parse a single CrossRef work item into unified format."""
    title = item.get("title", [""])[0] if item.get("title") else ""

    authors = []
    for author in item.get("author", []):
        given = author.get("given", "")
        family = author.get("family", "")
        authors.append(f"{given} {family}".strip())

    abstract = strip_jats_xml(item.get("abstract", ""))

    date = ""
    date_parts = item.get("published", {}).get("date-parts", [[]])
    if date_parts and date_parts[0]:
        parts = date_parts[0]
        year = parts[0] if len(parts) > 0 else 0
        month = parts[1] if len(parts) > 1 else 1
        day = parts[2] if len(parts) > 2 else 1
        date = f"{year:04d}-{month:02d}-{day:02d}"

    doi = item.get("DOI", "")

    return {
        "title": title,
        "authors": authors,
        "abstract": abstract,
        "doi": doi,
        "journal": journal_name,
        "date": date,
        "volume": item.get("volume", ""),
        "issue": item.get("issue", ""),
        "url": f"https://doi.org/{doi}" if doi else "",
    }


def load_config(config_path: str) -> dict:
    """Load config.yaml with defaults for optional fields."""
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    config.setdefault("fetch_rows", 5)
    config.setdefault("crossref_mailto", "")
    config.setdefault("journals", [])
    config.setdefault("scholars", [])
    return config


def fetch_journal(name: str, issn: str, rows: int = 20, mailto: str = "") -> list:
    """Fetch latest articles from a journal via CrossRef API."""
    url = f"https://api.crossref.org/journals/{issn}/works"
    params = {"rows": rows, "sort": "published", "order": "desc"}
    if mailto:
        params["mailto"] = mailto

    max_retries = 3
    for attempt in range(max_retries):
        try:
            resp = requests.get(url, params=params, timeout=30)
        except requests.RequestException as e:
            print(f"[{name}] Request error: {e}", file=sys.stderr)
            if attempt < max_retries - 1:
                time.sleep(2**attempt)
                continue
            return []

        if resp.status_code == 200:
            items = resp.json().get("message", {}).get("items", [])
            return [parse_crossref_item(item, name) for item in items]

        if attempt < max_retries - 1:
            print(f"[{name}] HTTP {resp.status_code}, retrying...", file=sys.stderr)
            time.sleep(2**attempt)
            continue

        print(
            f"[{name}] Failed after {max_retries} attempts: HTTP {resp.status_code}",
            file=sys.stderr,
        )
        return []

    return []


def fetch_scholar(name: str, orcid: str, rows: int = 5, mailto: str = "") -> list:
    """Fetch latest articles by a scholar via CrossRef ORCID filter."""
    url = "https://api.crossref.org/works"
    params = {
        "filter": f"orcid:{orcid}",
        "rows": rows,
        "sort": "published",
        "order": "desc",
    }
    if mailto:
        params["mailto"] = mailto

    max_retries = 3
    for attempt in range(max_retries):
        try:
            resp = requests.get(url, params=params, timeout=30)
        except requests.RequestException as e:
            print(f"[Scholar: {name}] Request error: {e}", file=sys.stderr)
            if attempt < max_retries - 1:
                time.sleep(2**attempt)
                continue
            return []

        if resp.status_code == 200:
            items = resp.json().get("message", {}).get("items", [])
            papers = []
            for item in items:
                journal = ""
                container = item.get("container-title", [])
                if container:
                    journal = container[0]
                paper = parse_crossref_item(item, journal)
                paper["scholar"] = name
                papers.append(paper)
            return papers

        if attempt < max_retries - 1:
            print(f"[Scholar: {name}] HTTP {resp.status_code}, retrying...", file=sys.stderr)
            time.sleep(2**attempt)
            continue

        print(
            f"[Scholar: {name}] Failed after {max_retries} attempts: HTTP {resp.status_code}",
            file=sys.stderr,
        )
        return []

    return []


def main():
    parser = argparse.ArgumentParser(description="Fetch sociology journal papers from CrossRef")
    parser.add_argument("--config", required=True, help="Path to config.yaml")
    args = parser.parse_args()

    config = load_config(args.config)
    all_papers = []

    for journal in config["journals"]:
        papers = fetch_journal(
            journal["name"],
            journal["issn"],
            rows=config["fetch_rows"],
            mailto=config["crossref_mailto"],
        )
        all_papers.extend(papers)
        print(f"[{journal['name']}] Fetched {len(papers)} papers", file=sys.stderr)

    for scholar in config["scholars"]:
        papers = fetch_scholar(
            scholar["name"],
            scholar["orcid"],
            rows=config["fetch_rows"],
            mailto=config["crossref_mailto"],
        )
        all_papers.extend(papers)
        print(f"[Scholar: {scholar['name']}] Fetched {len(papers)} papers", file=sys.stderr)

    # Deduplicate by DOI (journal and scholar may overlap)
    seen_dois = set()
    unique_papers = []
    for paper in all_papers:
        if paper["doi"] and paper["doi"] in seen_dois:
            continue
        seen_dois.add(paper["doi"])
        unique_papers.append(paper)

    json.dump(unique_papers, sys.stdout, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
