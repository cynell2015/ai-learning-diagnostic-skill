#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_DIR = ROOT / "schemas"


def main() -> int:
    if not SCHEMA_DIR.is_dir():
        print("ERROR: schemas directory missing", file=sys.stderr)
        return 1
    ok = True
    for path in sorted(SCHEMA_DIR.glob("*.json")):
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            print(f"ERROR: {path}: {exc}", file=sys.stderr)
            ok = False
    if ok:
        print(f"All {len(list(SCHEMA_DIR.glob('*.json')))} schemas parsed successfully.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
