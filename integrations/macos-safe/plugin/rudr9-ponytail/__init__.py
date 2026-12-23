"""
rudr9-ponytail — per-profile YAGNI reminder for Hermes Agent.

The plugin is intentionally limited to one documented hook. Profile intensity
comes from Hermes' HERMES_PROFILE environment variable; an optional environment
override is scoped to the current Hermes process.
"""
from __future__ import annotations

import os

ROLE_INTENSITY = {
    "default": "full",
    "planner": "ultra",
    "architect": "ultra",
    "vcm": "lite",
    "builder": "full",
    "security": "full",
    "performance": "full",
    "reviewer": "full",
}

LADDER = """
You are operating under Ponytail ({intensity}).
Ladder — stop at the first true rung:
1. Does it need to exist? (YAGNI)
2. Already in this codebase?
3. Stdlib / platform feature?
4. Installed dependency?
5. One clear line a reader understands?
6. Minimum code that fully works.
Finish every place the change must touch. Deletion beats addition.
Never cut: trust-boundary validation, data-loss prevention, security, accessibility, one real test for non-trivial logic.
End your reply with 1–2 lines: what you skipped + residual risk.
""".strip()


def get_intensity(profile: str | None = None) -> str:
    override = os.environ.get("PONYTAIL_DEFAULT_MODE", "").lower().strip()
    if override in {"lite", "full", "ultra", "off"}:
        return override
    active_profile = (profile or os.environ.get("HERMES_PROFILE", "default")).lower()
    return ROLE_INTENSITY.get(active_profile, "full")


def pre_llm_call(**kwargs):
    """Inject Ponytail guidance using Hermes' documented context field."""
    intensity = get_intensity()
    if intensity == "off":
        return None
    return {"context": LADDER.format(intensity=intensity)}


def register(ctx):
    """Register the per-turn context hook with Hermes."""
    ctx.register_hook("pre_llm_call", pre_llm_call)
