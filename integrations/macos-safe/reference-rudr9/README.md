# Supplied RUDR9 package reference

The uploaded ready-to-launch archive overlaps the RUDR9 core already present at the repository root (profiles, role assets, guard plugin, templates, installer, and architecture review). Those existing core files were intentionally not overlaid or replaced.

The following additional files from the archive are preserved here for inspection only:
- `READY.md`
- `fix-ollama-64k.sh`
- `launch.sh`
- `mcp-filter-strategies.md`

Do not run these reference scripts blindly on an existing ANNE/Hermes Mac:
- `fix-ollama-64k.sh --hermes-only` changes global provider/base URL and context keys; its systemd option is Linux-only.
- `launch.sh` may start the Hermes gateway.
- The uploaded installer writes role SOUL files and changes profile tool permissions.

Use the additive installer in the parent directory for Ponytail staging. Preserve live configuration and perform model-context changes only after verifying the actual Ollama-served context.
