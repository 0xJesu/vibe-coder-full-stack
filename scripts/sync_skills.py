#!/usr/bin/env python3
"""Mirror canonical .agents/skills into the project-local Claude Code path."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".agents" / "skills"
TARGET = ROOT / ".claude" / "skills"

if not SOURCE.is_dir():
    raise SystemExit(f"Canonical skills directory not found: {SOURCE}")

copied = 0
for skill_dir in sorted(path for path in SOURCE.iterdir() if path.is_dir()):
    source_skill = skill_dir / "SKILL.md"
    if not source_skill.is_file():
        continue
    target_skill_dir = TARGET / skill_dir.name
    if target_skill_dir.exists():
        shutil.rmtree(target_skill_dir)
    shutil.copytree(skill_dir, target_skill_dir)
    copied += 1

if copied == 0:
    raise SystemExit("No SKILL.md files found; nothing was mirrored.")
print(f"Mirrored {copied} skills from .agents/skills/ to .claude/skills/.")
