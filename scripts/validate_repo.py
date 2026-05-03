#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_LOCALE_KEYS = (
    "free_recall_start",
    "reflective_listening_prefix",
    "unverified_not_unknown",
    "ask_one_question",
    "hint_h0",
    "hint_h1",
    "hint_h2",
    "hint_h3",
    "hint_h4",
    "hint_h5",
    "hint_h6",
    "profile_evidence_required",
    "pressure_observation_disclaimer",
    "report_student_title",
    "report_parent_title",
    "report_teacher_title",
    "apology_premature_answer",
    "apology_over_inference",
    "next_step_prompt",
)

COMPLETE_LOCALES = ("zh-CN", "en-US", "ja-JP", "ko-KR")
PLACEHOLDER_LOCALES = ("es-ES", "fr-FR", "de-DE", "pt-BR")

PRIVACY_PATTERNS = [
    re.compile(r"\b\d{3}-\d{3}-\d{4}\b"),
    re.compile(r"\b1[3-9]\d{9}\b"),
    re.compile(r"\b\d{17}[\dXx]\b"),
    re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"),
]

FRONT_MATTER_KEYS = ("name", "description")


def fail(msg: str) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)


def extract_yaml_keys(text: str) -> set[str]:
    keys: set[str] = set()
    for line in text.splitlines():
        stripped = line.lstrip()
        if not stripped or stripped.startswith("#"):
            continue
        m = re.match(r"^([A-Za-z0-9_]+):\s*", stripped)
        if m:
            keys.add(m.group(1))
    return keys


def first_meaningful_line(text: str) -> str:
    for line in text.splitlines():
        if line.strip():
            return line.strip()
    return ""


def check_skill_front_matter(skill_path: Path) -> bool:
    text = skill_path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        fail("SKILL.md must start with YAML front matter.")
        return False
    end = text.find("\n---", 3)
    if end == -1:
        fail("SKILL.md front matter not closed.")
        return False
    fm = text[3:end]
    ok = True
    for key in FRONT_MATTER_KEYS:
        if f"{key}:" not in fm:
            fail(f"SKILL.md front matter missing `{key}` field.")
            ok = False
    return ok


def locale_prompts_path(locale: str) -> Path:
    return ROOT / "locales" / locale / "prompts.yaml"


def validate_complete_locale(locale: str) -> bool:
    path = locale_prompts_path(locale)
    if not path.is_file():
        fail(f"Missing prompts for complete locale `{locale}`.")
        return False
    text = path.read_text(encoding="utf-8")
    if first_meaningful_line(text) == "# LOCALE_PLACEHOLDER":
        fail(f"Locale `{locale}` marked as placeholder but listed as complete.")
        return False
    keys = extract_yaml_keys(text)
    missing = [k for k in REQUIRED_LOCALE_KEYS if k not in keys]
    if missing:
        fail(f"Locale `{locale}` missing keys: {', '.join(missing)}")
        return False
    return True


def validate_placeholder_locale(locale: str) -> bool:
    path = locale_prompts_path(locale)
    if not path.is_file():
        fail(f"Missing prompts for placeholder locale `{locale}`.")
        return False
    text = path.read_text(encoding="utf-8")
    if first_meaningful_line(text) != "# LOCALE_PLACEHOLDER":
        fail(f"Placeholder locale `{locale}` must start prompts.yaml with `# LOCALE_PLACEHOLDER`.")
        return False
    return True


def validate_json_dir(pattern: str) -> bool:
    ok = True
    for path in ROOT.glob(pattern):
        if path.suffix.lower() != ".json":
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            fail(f"Invalid JSON: {path}: {exc}")
            ok = False
    return ok


def scan_privacy() -> bool:
    ok = True
    for path in ROOT.rglob("*"):
        if path.is_dir():
            continue
        if ".git" in path.parts:
            continue
        if path.suffix.lower() not in {
            ".md",
            ".yaml",
            ".yml",
            ".json",
            ".txt",
            ".py",
            ".mmd",
        }:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for rx in PRIVACY_PATTERNS:
            if rx.search(text):
                fail(
                    f"Possible privacy pattern in {path} ({rx.pattern}); use fictional data only."
                )
                ok = False
                break
    return ok


def main() -> int:
    ok = True

    required_dirs = [
        ROOT / "skills" / "learning-diagnostic",
        ROOT / "skills" / "learning-diagnostic" / "references",
        ROOT / "skills" / "learning-diagnostic" / "assets" / "templates",
        ROOT / "skills" / "learning-diagnostic" / "assets" / "diagrams",
        ROOT / "docs",
        ROOT / "schemas",
        ROOT / "locales",
        ROOT / "examples",
        ROOT / "evals" / "cases",
        ROOT / "adapters",
        ROOT / "scripts",
    ]

    for directory in required_dirs:
        if not directory.is_dir():
            fail(f"Missing directory: {directory}")
            ok = False

    for file_path in (ROOT / "README.md", ROOT / "LICENSE", ROOT / "AGENTS.md"):
        if not file_path.is_file():
            fail(f"Missing required file: {file_path}")
            ok = False

    skill_md = ROOT / "skills" / "learning-diagnostic" / "SKILL.md"
    if not skill_md.is_file():
        fail("Missing skills/learning-diagnostic/SKILL.md")
        ok = False
    else:
        ok &= check_skill_front_matter(skill_md)

    for locale in COMPLETE_LOCALES:
        ok &= validate_complete_locale(locale)

    for locale in PLACEHOLDER_LOCALES:
        ok &= validate_placeholder_locale(locale)

    schema_dir = ROOT / "schemas"
    if not schema_dir.is_dir():
        fail("Missing schemas directory")
        ok = False
    else:
        schemas = list(schema_dir.glob("*.json"))
        if len(schemas) < 5:
            fail(f"Expected at least 5 JSON schemas, found {len(schemas)}")
            ok = False
        ok &= validate_json_dir("schemas/*.json")

    ok &= validate_json_dir("evals/cases/*.json")

    for diagram in ("architecture.mmd", "diagnosis-flow.mmd"):
        path = ROOT / "skills" / "learning-diagnostic" / "assets" / "diagrams" / diagram
        if not path.is_file():
            fail(f"Missing diagram {path}")
            ok = False

    wf = ROOT / ".github" / "workflows" / "validate.yml"
    if not wf.is_file():
        fail("Missing GitHub workflow .github/workflows/validate.yml")
        ok = False

    ok &= scan_privacy()

    if ok:
        print("Repository validation passed.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
