"""
rudr9-ponytail — always-on intensity injector for RUDR9 profiles.

Injects a short system reminder on every turn. Intensity is read from the
profile name or PONYTAIL_DEFAULT_MODE environment override.
"""
from __future__ import annotations

import os
from typing import Any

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
    env = os.environ.get("PONYTAIL_DEFAULT_MODE", "").lower().strip()
    if env in {"lite", "full", "ultra", "off"}:
        return env
    profile = (profile or os.environ.get("HERMES_PROFILE", "default")).lower()
    return ROLE_INTENSITY.get(profile, "full")


def pre_llm_call(context: dict[str, Any]) -> dict[str, Any] | None:
    intensity = get_intensity(context.get("profile"))
    if intensity == "off":
        return None
    reminder = LADDER.format(intensity=intensity)
    return {
        "system_append": reminder,
        "metadata": {"ponytail_intensity": intensity},
    }


def on_command(command: str, args: str, context: dict[str, Any]) -> str | None:
    cmd = command.lower().strip()
    if cmd == "ponytail":
        level = (args or "").strip().lower()
        if level in {"lite", "full", "ultra", "off"}:
            os.environ["PONYTAIL_DEFAULT_MODE"] = level
            return f"Ponytail intensity set to **{level}** for this process."
        current = get_intensity(context.get("profile"))
        return f"Current Ponytail intensity: **{current}**. Usage: /ponytail lite|full|ultra|off"
    if cmd in {"ponytail-review", "ponytail-audit", "ponytail-debt", "ponytail-help", "ponytail-gain"}:
        return None
    return None
