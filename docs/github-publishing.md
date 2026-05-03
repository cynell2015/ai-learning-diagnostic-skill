# Publishing to GitHub

## Prerequisites

- `git` installed.
- Optional: [GitHub CLI](https://cli.github.com/) (`gh`) authenticated via `gh auth login`.

## Local validation

```bash
python3 scripts/validate_repo.py
python3 scripts/validate_schemas.py
python3 skills/learning-diagnostic/scripts/validate_skill.py
```

## Initialize git

```bash
git init
git add .
git commit -m "Initial release: AI Learning Diagnostic Skill v0.1.0"
```

## Create & push with GitHub CLI

Check auth:

```bash
gh auth status
```

Create public repo and push:

```bash
gh repo create ai-learning-diagnostic-skill \
  --public \
  --description "Multilingual, platform-agnostic AI learning diagnostic skill framework" \
  --source=. \
  --remote=origin \
  --push
```

## Topics (optional)

```bash
gh repo edit owner/ai-learning-diagnostic-skill --add-topic ai --add-topic education --add-topic agent-skill --add-topic ai-tutor --add-topic learning-diagnosis --add-topic multilingual --add-topic edtech
```

Replace `owner` with your username or organization. (On some CLI versions you may need a single `--add-topic` with commas—use `gh repo edit --help`.)

## Release

```bash
gh release create v0.1.0 \
  --title "v0.1.0 - Initial AI Learning Diagnostic Skill" \
  --notes "Initial release with core skill, multilingual resources, schemas, examples, evals, and platform adapters."
```

## Without GitHub CLI

Create an empty public repository in the GitHub web UI, then:

```bash
git remote add origin https://github.com/<you>/ai-learning-diagnostic-skill.git
git branch -M main
git push -u origin main
```

Do **not** claim publication succeeded until `git push` completes.
