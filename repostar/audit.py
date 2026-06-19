from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass
class AuditResult:
    score: int
    present: list[str]
    missing: list[str]
    topics: list[str]


CHECKS: list[tuple[str, tuple[str, ...], int]] = [
    ("README", ("README.md", "readme.md"), 15),
    ("License", ("LICENSE", "LICENSE.md"), 10),
    ("Install instructions", ("pyproject.toml", "package.json", "Cargo.toml", "go.mod"), 10),
    ("Tests", ("tests", "__tests__", "test"), 10),
    ("CI", (".github/workflows",), 10),
    ("Docker", ("Dockerfile", "docker-compose.yml", "compose.yml"), 6),
    ("Examples", ("examples", "demo", "sample"), 8),
    ("Screenshots or assets", ("assets", "docs", "media"), 8),
    ("Contributing guide", ("CONTRIBUTING.md",), 5),
    ("Changelog", ("CHANGELOG.md",), 4),
    ("Security policy", ("SECURITY.md",), 4),
    ("Issue templates", (".github/ISSUE_TEMPLATE",), 5),
    ("CLI or app entrypoint", ("src", "app", "cli.py", "main.py", "*/cli.py"), 5),
]


TOPIC_KEYWORDS = {
    "ai": ["openai", "llm", "agent", "prompt", "rag", "model"],
    "developer-tools": ["cli", "github", "dev", "repo", "code"],
    "python": ["pyproject.toml", "requirements.txt", ".py"],
    "typescript": ["package.json", "tsconfig.json", ".ts"],
    "fastapi": ["fastapi"],
    "video": ["ffmpeg", "video", "subtitle", "ocr"],
    "finops": ["budget", "cost", "usage", "billing"],
    "open-source": ["license", "contributing", "readme"],
}


def exists_any(root: Path, candidates: tuple[str, ...]) -> bool:
    for candidate in candidates:
        if "*" in candidate and any(root.glob(candidate)):
            return True
        if (root / candidate).exists():
            return True
    return False


def corpus(root: Path) -> str:
    chunks: list[str] = []
    for name in ["README.md", "pyproject.toml", "package.json", "Cargo.toml", "go.mod"]:
        path = root / name
        if path.exists() and path.is_file():
            chunks.append(path.read_text(encoding="utf-8", errors="ignore")[:8000])
    chunks.extend(path.name for path in root.rglob("*") if path.is_file())
    return "\n".join(chunks).lower()


def suggest_topics(root: Path) -> list[str]:
    text = corpus(root)
    topics = []
    for topic, keywords in TOPIC_KEYWORDS.items():
        if any(keyword in text for keyword in keywords):
            topics.append(topic)
    return topics[:12] or ["open-source", "developer-tools"]


def audit(root: str | Path) -> AuditResult:
    root = Path(root).resolve()
    present: list[str] = []
    missing: list[str] = []
    score = 0
    for label, candidates, points in CHECKS:
        if exists_any(root, candidates):
            present.append(label)
            score += points
        else:
            missing.append(label)
    return AuditResult(score=min(score, 100), present=present, missing=missing, topics=suggest_topics(root))
