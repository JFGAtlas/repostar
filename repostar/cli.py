from __future__ import annotations

import argparse
from pathlib import Path

from .audit import audit
from .render import render_launch


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit and package an open-source repo for launch.")
    parser.add_argument("repo", nargs="?", default=".", help="Repository path")
    parser.add_argument("--write", action="store_true", help="Write LAUNCH.md into the repo")
    args = parser.parse_args()

    root = Path(args.repo).resolve()
    result = audit(root)
    launch = render_launch(root, result)

    print(f"RepoStar score: {result.score}/100")
    print("Suggested topics:", ", ".join(result.topics))
    if result.missing:
        print("Missing:", ", ".join(result.missing))
    else:
        print("Missing: none")

    if args.write:
        output = root / "LAUNCH.md"
        output.write_text(launch, encoding="utf-8")
        print(f"Wrote {output}")
    else:
        print()
        print(launch)
