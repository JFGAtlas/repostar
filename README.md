# RepoStar

Turn a quiet repository into a launch-ready open-source project.

RepoStar audits your repo, scores its "star readiness", generates a launch checklist, suggests GitHub topics, and writes copy for README sections, X/Twitter, Hacker News, Reddit, Product Hunt, and Chinese developer communities.

It is intentionally local and deterministic. No API key is required for the default workflow.

## Features

- Repository star-readiness score
- README, license, tests, CI, screenshots, demo, and packaging checks
- Topic suggestions based on files and keywords
- `LAUNCH.md` generation
- Social post drafts for multiple channels
- Zero external services

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

repostar /path/to/your/repo
```

Write the launch kit into the target repo:

```bash
repostar /path/to/your/repo --write
```

## Example Output

```text
RepoStar score: 72/100
Missing: screenshots, CI, demo GIF
Suggested topics: ai-tools, cli, open-source, developer-tools
Wrote LAUNCH.md
```

## Why Stars Happen

Stars are not only about code quality. They are about clarity:

- Can people understand the promise in 10 seconds?
- Can they run it in 2 minutes?
- Can they trust it enough to try it?
- Can they share it without rewriting your pitch?

RepoStar helps you package that clarity.

## Roadmap

- Optional AI rewrite mode
- GitHub API topic updater
- Screenshot/GIF checklist automation
- Issue template generation
- Release note generator

## License

MIT
