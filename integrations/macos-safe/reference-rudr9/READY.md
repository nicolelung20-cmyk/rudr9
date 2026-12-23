# RUDR9 — Ready to Launch (Local-First Upgrade)

Phone-friendly summary. Do this on the machine that will run Hermes.

## What changed

- MCP servers now enabled by default with tight tool filters.
- Context7 (docs) → Architect + Builder.
- GitHub (whitelist only) → default / VCM / Reviewer.
- project_fs placeholder → Builder (activated with `--with-project`).
- Kanban stays sequential (`max_in_progress_per_profile: 1`) for speed and cost.
- Preflight checks Ollama.
- `launch.sh` added — one command to bring the team up.

## Fast path (already have Hermes)

```bash
cd /path/to/rudr9
./install.sh
./launch.sh
```

Then:

```bash
hermes -p default chat
```

## Local free path (Ollama)

The source notes recommend a model that supports at least 64k context and matching Hermes and Ollama context settings. Do not pull a new model or change the current provider/base URL without explicit review.

## MCP allocation

| Role | MCPs | Why |
|---|---|---|
| default (CTO) | github (whitelist) | Orchestration + PR visibility |
| planner | none extra | Specs only |
| architect | context7 | Current library contracts |
| vcm | github (whitelist) | Branches / PRs |
| builder | context7 + project_fs | Code + current docs |
| security | none extra | Read-only review |
| performance | none extra | Read-only review |
| reviewer | github (whitelist) | Final gate + PR context |

## Authority

1. Per-profile toolset disables.
2. `rudr9-guard` pre-tool-call plugin.
3. SOUL.md limitations as secondary guidance.

## After launch

```bash
hermes kanban list
hermes -p default chat
/reload-mcp
```

## Important context warning

The source archive contains Linux systemd instructions and a script that can change Hermes provider, base URL, and context settings. Those are reference-only here. Confirm the live model's served context before setting Hermes to 65,536; never set the client context above what the server actually serves.
