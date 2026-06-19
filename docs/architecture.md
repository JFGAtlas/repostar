# Architecture

RepoStar is deterministic by default:

1. Scan common repository files and folders.
2. Score launch readiness from visible project signals.
3. Suggest GitHub topics from local keywords.
4. Render a portable `LAUNCH.md` checklist and launch copy.

```text
repository -> audit checks -> score + topics -> launch kit
```

The core audit engine has no network dependency. Optional AI-assisted writing or GitHub API updates can be added later as separate commands.
