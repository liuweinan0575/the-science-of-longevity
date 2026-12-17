# -*- coding: utf-8 -*-
"""Validate the content directory structure.

Usage:
    python scripts/check_content.py
"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent

EXPECTED_PARTS = {
    "part1-aging-mechanisms": 12,
    "part2-anti-aging-approaches": 17,
    "part3-how-to-live-longer": 9,
    "part4-age-specific-strategies": 6,
    "part5-wealth-and-longevity": 4,
    "part6-blue-zones": 4,
}

LANGUAGE_SECTIONS = {
    "zh-CN": ["## 本章要点", "## 参考文献"],
    "en": ["## Key Points", "## References"],
}


def check_language(lang: str, errors: list):
    lang_dir = ROOT / "content" / lang
    if not lang_dir.exists():
        return
    if not list(lang_dir.glob("part*/[0-9][0-9]-*.md")):
        # Planned language (e.g. translation not started yet): skip validation.
        return
    sections = LANGUAGE_SECTIONS.get(lang, [])

    for name in ["00-introduction.md", "90-conclusion.md"]:
        if not (lang_dir / name).exists():
            errors.append(f"{lang}: missing {name}")

    numbers = []
    for part, count in EXPECTED_PARTS.items():
        files = sorted((lang_dir / part).glob("[0-9][0-9]-*.md"))
        if len(files) != count:
            errors.append(f"{lang}: {part} expected {count} chapters, found {len(files)}")
        for f in files:
            text = f.read_text(encoding="utf-8")
            if not text.lstrip().startswith("# "):
                errors.append(f"{lang}: {f.relative_to(lang_dir)} does not start with an H1 heading")
            for sec in sections:
                if sec not in text:
                    errors.append(f"{lang}: {f.relative_to(lang_dir)} missing section '{sec}'")
            try:
                numbers.append(int(f.name[:2]))
            except ValueError:
                errors.append(f"{lang}: bad chapter filename {f.name}")

    expected_numbers = list(range(1, 53))
    if sorted(numbers) != expected_numbers:
        missing = sorted(set(expected_numbers) - set(numbers))
        extra = sorted(set(numbers) - set(expected_numbers))
        if missing:
            errors.append(f"{lang}: missing chapter numbers {missing}")
        if extra:
            errors.append(f"{lang}: unexpected chapter numbers {extra}")

    appendices = sorted((lang_dir / "appendices").glob("[A-Z]-*.md"))
    if len(appendices) != 8:
        errors.append(f"{lang}: expected 8 appendices, found {len(appendices)}")
    else:
        letters = [f.name[0] for f in appendices]
        if letters != list("ABCDEFGH"):
            errors.append(f"{lang}: expected appendix letters A-H, found {letters}")


def main():
    errors = []
    for lang in LANGUAGE_SECTIONS:
        check_language(lang, errors)

    if errors:
        print("Content check FAILED:")
        for e in errors:
            print(" -", e)
        sys.exit(1)

    print("Content check passed.")
    for lang in LANGUAGE_SECTIONS:
        lang_dir = ROOT / "content" / lang
        if lang_dir.exists():
            chapters = len(list(lang_dir.glob("part*/[0-9][0-9]-*.md")))
            print(f"  {lang}: {chapters} chapters")


if __name__ == "__main__":
    main()
