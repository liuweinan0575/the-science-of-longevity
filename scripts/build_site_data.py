# -*- coding: utf-8 -*-
"""Wrap static JSON data as JS globals so pages work offline (file://) without fetch().

Usage:
    python scripts/build_site_data.py

Generates:
    website/data/regions.js
    website/data/bluezones.js
    website/data/knowledge.js
    website/vendor/countries-110m.js
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "website"

TARGETS = [
    (SITE / "data" / "regions.json", SITE / "data" / "regions.js", "REGIONS_DATA"),
    (SITE / "data" / "bluezones.json", SITE / "data" / "bluezones.js", "BLUEZONES_DATA"),
    (SITE / "data" / "knowledge.json", SITE / "data" / "knowledge.js", "KNOWLEDGE_DATA"),
    (SITE / "data" / "life.json", SITE / "data" / "life.js", "LIFE_DATA"),
    (SITE / "vendor" / "countries-110m.json", SITE / "vendor" / "countries-110m.js", "WORLD_ATLAS"),
]


def main():
    for src, dst, name in TARGETS:
        if not src.exists():
            raise SystemExit(f"Missing source data: {src}")
        data = json.loads(src.read_text(encoding="utf-8"))
        dst.write_text(
            "window." + name + " = " + json.dumps(data, ensure_ascii=False) + ";\n",
            encoding="utf-8",
        )
        print(f"Wrote {dst.relative_to(ROOT)} ({dst.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
