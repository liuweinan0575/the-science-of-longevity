# -*- coding: utf-8 -*-
"""Add Crossref DOI links to chapter references when a confident match is found.

A match requires a normalized title similarity >= 0.95 and a publication year
within one year of the reference year. Existing DOIs and Chinese references are
left untouched. Run with --dry-run to preview.
"""
from pathlib import Path
import difflib
import json
import re
import sys
import time
import unicodedata

import requests

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "zh-CN"
CACHE_PATH = ROOT / "scripts" / ".crossref_cache.json"
CROSSREF = "https://api.crossref.org/works"
HEADERS = {"User-Agent": "longevity-handbook-refs/1.0 (academic reference verification)"}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def parse_ref(ref: str):
    m = re.search(r"\((\d{4})[a-z]?\)\.\s*", ref)
    if not m:
        return None, None
    year = m.group(1)
    rest = ref[m.end():].strip()
    if rest.startswith("*"):
        m2 = re.match(r"\*([^*]+)\*", rest)
        if m2:
            return year, m2.group(1).strip().rstrip(".")
    m2 = re.match(r"(.+?)[.?!]\s*\*", rest)
    if m2:
        return year, m2.group(1).strip()
    m2 = re.match(r"(.+?)[.?!]\s", rest)
    if m2:
        return year, m2.group(1).strip()
    return year, rest


def load_cache():
    if CACHE_PATH.exists():
        return json.loads(CACHE_PATH.read_text(encoding="utf-8"))
    return {}


def lookup(session, cache, query):
    if query in cache:
        return cache[query]
    resp = session.get(CROSSREF, params={"query.bibliographic": query, "rows": 5}, timeout=25)
    resp.raise_for_status()
    items = resp.json()["message"]["items"]
    cache[query] = [
        {
            "doi": it.get("DOI"),
            "title": " ".join(it.get("title") or []),
            "year": ((it.get("issued", {}).get("date-parts") or [[None]])[0] or [None])[0],
        }
        for it in items
    ]
    return cache[query]


def main():
    dry = "--dry-run" in sys.argv
    cache = load_cache()
    session = requests.Session()
    session.headers.update(HEADERS)
    added = skipped = checked = 0
    log = []
    for path in sorted(CONTENT.glob("part*/[0-9][0-9]-*.md")):
        text = path.read_text(encoding="utf-8")
        if "## 参考文献与延伸阅读" not in text:
            continue
        head, sep, tail = text.partition("## 参考文献与延伸阅读")
        new_lines = []
        changed = False
        for line in tail.splitlines():
            stripped = line.strip()
            if not stripped.startswith("- ") or "doi.org" in stripped.lower():
                new_lines.append(line)
                continue
            ref = stripped[2:]
            year, title = parse_ref(ref)
            if not year or re.search(r"[\u4e00-\u9fff]", ref):
                new_lines.append(line)
                continue
            checked += 1
            try:
                cands = lookup(session, cache, re.sub(r"\*", "", ref))
            except Exception as exc:  # network hiccup: leave reference unchanged
                log.append(f"ERROR {path.name}: {exc}")
                new_lines.append(line)
                continue
            best = None
            for c in cands:
                sim = difflib.SequenceMatcher(None, norm(title), norm(c["title"])).ratio()
                y_ok = c["year"] is not None and abs(int(c["year"]) - int(year)) <= 1
                if y_ok and (best is None or sim > best[0]):
                    best = (sim, c)
            if best and best[0] >= 0.95 and best[1]["doi"]:
                doi = best[1]["doi"]
                new_ref = ref.rstrip()
                if new_ref.endswith("."):
                    new_ref += f" https://doi.org/{doi}"
                else:
                    new_ref = new_ref.rstrip(".") + f". https://doi.org/{doi}"
                new_lines.append("- " + new_ref)
                changed = True
                added += 1
                log.append(f"ADD {path.name}: {title[:70]} -> {doi} ({best[0]:.2f})")
            else:
                skipped += 1
                if best:
                    log.append(f"SKIP {path.name}: {title[:60]} best={best[0]:.2f} {best[1]['doi']}")
                new_lines.append(line)
            if checked % 20 == 0:
                CACHE_PATH.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
                time.sleep(0.1)
        if changed and not dry:
            path.write_text(head + sep + "\n" + "\n".join(new_lines).strip() + "\n", encoding="utf-8")
    CACHE_PATH.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"checked={checked} added={added} skipped={skipped} dry_run={dry}")
    (ROOT / "docs" / "doi-enrichment-log.txt").write_text("\n".join(log) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
