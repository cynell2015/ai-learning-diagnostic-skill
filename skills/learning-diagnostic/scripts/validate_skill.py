#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SKILL_DIR = ROOT / "skills" / "learning-diagnostic"


def main() -> int:
    ok = True
    skill_md = SKILL_DIR / "SKILL.md"
    if not skill_md.is_file():
        print("ERROR: SKILL.md missing", file=sys.stderr)
        return 1
    text = skill_md.read_text(encoding="utf-8")
    if not text.startswith("---"):
        print("ERROR: SKILL.md missing front matter", file=sys.stderr)
        ok = False
    elif "name:" not in text.split("---", 2)[1]:
        print("ERROR: SKILL.md front matter missing name", file=sys.stderr)
        ok = False

    ref_dir = SKILL_DIR / "references"
    refs = sorted(ref_dir.glob("*.md")) if ref_dir.is_dir() else []
    if len(refs) < 6:
        print(f"ERROR: expected >=6 reference files, found {len(refs)}", file=sys.stderr)
        ok = False

    tmpl_dir = SKILL_DIR / "assets" / "templates"
    tmpls = sorted(tmpl_dir.glob("*.md")) if tmpl_dir.is_dir() else []
    if len(tmpls) < 5:
        print(f"ERROR: expected >=5 templates, found {len(tmpls)}", file=sys.stderr)
        ok = False

    for name in ("architecture.mmd", "diagnosis-flow.mmd"):
        path = SKILL_DIR / "assets" / "diagrams" / name
        if not path.is_file():
            print(f"ERROR: missing diagram {path}", file=sys.stderr)
            ok = False

    if ok:
        print("Skill package validation passed.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
