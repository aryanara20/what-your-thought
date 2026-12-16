#!/usr/bin/env python3
"""Install What Your Thought into supported agent skill directories."""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

SKILL_NAME = "what-your-thought"
SOURCE = Path(__file__).resolve().parent / SKILL_NAME

# These are the conventional skill discovery directories for each agent.
# User-scope is global; project-scope is relative to the current directory.
USER_DIRS = {
    "claude": Path.home() / ".claude" / "skills",
    "codex": Path.home() / ".agents" / "skills",
    "opencode": Path.home() / ".config" / "opencode" / "skill",
    "hermes": Path.home() / ".hermes" / "skills",
    "muse": Path.home() / "workspace" / "custom-skills",
}
PROJECT_DIRS = {
    "claude": Path(".claude") / "skills",
    "codex": Path(".agents") / "skills",
    "opencode": Path(".opencode") / "skill",
    "hermes": Path(".hermes") / "skills",
    "muse": Path("workspace") / "custom-skills",
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Install the What Your Thought AI agent skill")
    parser.add_argument(
        "--agent", choices=["all", *USER_DIRS], default="all",
        help="Target one agent or all supported skill directories (default: all)",
    )
    parser.add_argument(
        "--scope", choices=["user", "project"], default="user",
        help="Install for your user account or the current project (default: user)",
    )
    parser.add_argument(
        "--force", action="store_true",
        help="Replace an existing installation with this version",
    )
    args = parser.parse_args()

    if not (SOURCE / "SKILL.md").is_file():
        print(f"Skill source not found: {SOURCE / 'SKILL.md'}", file=sys.stderr)
        return 1

    names = list(USER_DIRS) if args.agent == "all" else [args.agent]
    roots = USER_DIRS if args.scope == "user" else PROJECT_DIRS
    installed = []
    skipped = []
    for name in names:
        destination = (Path.home() / roots[name] if args.scope == "project" and roots[name].is_absolute()
                       else (Path.cwd() / roots[name] if args.scope == "project" else roots[name])) / SKILL_NAME
        if destination.exists() and not args.force:
            skipped.append(destination)
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists():
            shutil.rmtree(destination)
        shutil.copytree(SOURCE, destination)
        installed.append(destination)

    for path in installed:
        print(f"Installed: {path}")
    for path in skipped:
        print(f"Skipped (already exists; use --force to replace): {path}")
    if not installed and not skipped:
        print("No installation targets selected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
