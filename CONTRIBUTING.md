# Contributing

Thanks for helping improve RepoStar.

## Local Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
ruff check .
```

## Pull Requests

- Keep audit rules deterministic unless a feature is explicitly marked AI-assisted.
- Add tests for new checks, scoring, or rendering changes.
- Update the README when CLI flags or output sections change.

## Good First Issues

- Add more launch channels.
- Add language presets.
- Improve topic suggestions.
