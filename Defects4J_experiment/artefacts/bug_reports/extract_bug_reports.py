import os
import re
import csv
import time
import random
from pathlib import Path
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup
import trafilatura

# =========================
# CONFIG (edit as needed)
# =========================
INPUT_CSV  = r"selected-bug-urls-new.csv"   # columns: key,project,bug.id,report.id,report.url
OUTPUT_DIR = r"bugs_text"               # where .txt files go
INDEX_CSV  = r"bugs_index.csv"          # mapping -> outfile
URL_COLUMN = "report.url"
HTTP_TIMEOUT = 20.0
POLITE_DELAY = 0.6                                       # seconds between requests
MAX_CHARS   = 8000                                       # clip long pages
USER_AGENT  = "BugTextExtractor/1.0 (+research; contact@example.com)"

# ---------- helpers ----------

def polite_get(url: str, timeout: float, ua: str, retries: int = 2, backoff: float = 1.5):
    headers = {"User-Agent": ua, "Accept": "text/html,application/xhtml+xml"}
    last_exc = None
    for i in range(retries + 1):
        try:
            r = requests.get(url, headers=headers, timeout=timeout)
            if r.status_code in (429, 503):
                time.sleep((backoff ** i) + random.uniform(0, 0.5))
                continue
            r.raise_for_status()
            return r
        except Exception as e:
            last_exc = e
            time.sleep((backoff ** i) + 0.2)
    raise last_exc

def extract_main_text(html: str, base_url: str) -> str:
    # 1) Trafilatura (best-quality boilerplate removal)
    extracted = trafilatura.extract(
        html,
        include_comments=False,
        include_tables=False,
        include_links=False,
        no_fallback=False,
        favor_recall=True,
        url=base_url,
    )
    if extracted and extracted.strip():
        return extracted.strip()

    # 2) Simple fallback
    soup = BeautifulSoup(html, "lxml")
    for bad in soup(["script", "style", "nav", "header", "footer", "noscript"]):
        bad.extract()
    text = soup.get_text(separator="\n")
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def trim_text(text: str, max_chars: int) -> str:
    if len(text) <= max_chars:
        return text
    cut = text[:max_chars]
    last_period = cut.rfind(".")
    if last_period > max_chars * 0.6:
        return cut[:last_period+1]
    return cut + "…"

def rows_from_csv(path: str):
    """Yield dict rows with normalized fields: key, project, bug.id, report.url."""
    with open(path, newline="", encoding="utf-8") as f:
        rdr = csv.DictReader(f)
        fns = [c.strip() for c in (rdr.fieldnames or [])]

        # Find columns (robust to slight renames)
        col_key   = "key"         if "key" in fns else None
        col_proj  = "project"     if "project" in fns else None
        col_bug   = "bug.id"      if "bug.id" in fns else None
        col_url   = URL_COLUMN    if URL_COLUMN in fns else None
        if not col_url:
            # common fallbacks
            for c in ("url", "report.url", "link", "href"):
                if c in fns:
                    col_url = c
                    break
        if not col_url:
            raise ValueError(f"Could not locate URL column in {path}. Columns: {fns}")

        for row in rdr:
            url = (row.get(col_url) or "").strip()
            if not url:
                continue

            project = (row.get(col_proj) or "").strip()
            bug_id  = (row.get(col_bug) or "").strip()

            # Fallback: derive from key if needed (e.g., "chart-5")
            if (not project or not bug_id) and col_key and row.get(col_key):
                key = row[col_key].strip().lower()
                if "-" in key:
                    p, b = key.split("-", 1)
                    project = project or p
                    bug_id  = bug_id or b

            if not project or not bug_id:
                # Skip incomplete rows quietly; or raise if you prefer
                # raise ValueError(f"Incomplete row: {row}")
                continue

            yield {
                "key": f"{project.lower()}-{bug_id}",
                "project": project,
                "bug.id": bug_id,
                "report.url": url,
            }

# ---------- main ----------

def run():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Deduplicate by key so we don't overwrite multiple times in one run
    seen_keys = set()
    index_rows = []

    for row in rows_from_csv(INPUT_CSV):
        key = row["key"].lower()
        if key in seen_keys:
            continue
        seen_keys.add(key)

        project = row["project"].strip()
        bug_id  = row["bug.id"].strip()
        url     = row["report.url"]

        # Build desired filename: <Project><BugID>.txt (e.g., Chart5.txt)
        project_cap = project[:1].upper() + project[1:].lower()
        outfile = os.path.join(OUTPUT_DIR, f"{project_cap}{bug_id}.txt")

        try:
            r = polite_get(url, timeout=HTTP_TIMEOUT, ua=USER_AGENT)
            text = extract_main_text(r.text, base_url=url)
            text = trim_text(text, MAX_CHARS)

            with open(outfile, "w", encoding="utf-8", newline="") as f:
                f.write(text)

            index_rows.append({
                "key": key,
                "project": project_cap,
                "bug.id": bug_id,
                "report.url": url,
                "outfile": outfile
            })
            print(f"[OK] {key} -> {outfile} ({len(text)} chars)")

        except Exception as e:
            print(f"[ERR] {key} :: {url} :: {e}")

        finally:
            time.sleep(POLITE_DELAY + random.uniform(0, 0.2))

    # Write index CSV
    if index_rows:
        fieldnames = ["key", "project", "bug.id", "report.url", "outfile"]
        with open(INDEX_CSV, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(index_rows)
        print(f"\nWrote index CSV: {INDEX_CSV}")

if __name__ == "__main__":
    run()

