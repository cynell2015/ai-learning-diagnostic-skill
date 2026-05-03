#!/usr/bin/env python3
"""Emit a simple locale index to stdout (JSON) for tooling."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCALES = ROOT / "locales"
REQUIRED_FILES = ("prompts.yaml", "messages.yaml", "glossary.yaml", "report-labels.yaml")


def is_placeholder(prompts: Path) -> bool:
    text = prompts.read_text(encoding="utf-8")
    for line in text.splitlines():
        if line.strip():
            return line.strip() == "# LOCALE_PLACEHOLDER"
    return False


def main() -> None:
    entries = []
    if not LOCALES.is_dir():
        print(json.dumps({"locales": []}, indent=2))
        return
    for child in sorted(LOCALES.iterdir()):
        if not child.is_dir():
            continue
        missing = [name for name in REQUIRED_FILES if not (child / name).is_file()]
        prompts = child / "prompts.yaml"
        placeholder = prompts.is_file() and is_placeholder(prompts)
        entries.append(
            {
                "locale": child.name,
                "complete": not placeholder and not missing,
                "placeholder": placeholder,
                "missing_files": missing,
            }
        )
    print(json.dumps({"locales": entries}, indent=2))


if __name__ == "__main__":
    main()
