#!/usr/bin/env python3
"""Install the full Vibe Coder kit into an existing application repository."""
from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
TREE_COPIES = [
    (".agents/skills", ".agents/skills"),
    (".claude/skills", ".claude/skills"),
    ("docs", ".vibe-kit/docs"),
    ("education", ".vibe-kit/education"),
    ("starter", ".vibe-kit/starter"),
]
FILE_COPIES = [
    ("README.md", ".vibe-kit/README.md"),
    ("AGENTS.md", ".vibe-kit/AGENTS.md"),
    ("LICENSE-NOTICE.md", ".vibe-kit/LICENSE-NOTICE.md"),
]
PROJECT_ENTRYPOINT = """# Vibe Coder Kit entry point

The full skill library is in `.agents/skills/`; `.claude/skills/` is the Claude/Cline-compatible mirror. The learning and reusable reference material is under `.vibe-kit/`.

Before a task, read this file and the app's existing `AGENTS.md` (if present). Inspect the app and choose only the relevant skill(s) from `.agents/skills/README.md`; skill files are available on demand, not a checklist to apply all at once. Treat `.vibe-kit/docs/` and `.vibe-kit/starter/` as learning references and templates—not as facts about this application.

Use the application-specific documents in `docs/` as the source of truth. Reconcile existing docs before editing them. Explain changes in plain language, run relevant checks, review the diff, protect secrets and data, and wait for explicit approval before production-impacting changes or deployment.

Source repository: https://github.com/0xJesu/vibe-coder-full-stack
"""
PROJECT_AGENTS = """# Project instructions

Read `VIBE-KIT.md` and inspect the existing application before changing code. Select and read only the relevant skill(s) in `.agents/skills/`; use `.agents/skills/README.md` to choose. Keep app-specific requirements, architecture, design, API, testing, security, operations, and project memory in the corresponding `docs/` files. Make small, testable changes, explain them in plain language, protect secrets and data, review the diff, and obtain approval before production changes or deployment.
"""


def copy_tree(relative_source: str, relative_destination: str, target: Path, dry_run: bool) -> tuple[int, int]:
    source = ROOT / relative_source
    if not source.is_dir():
        raise FileNotFoundError(f"Required kit directory is missing: {source}")
    copied = skipped = 0
    for source_file in sorted(source.rglob("*")):
        if not source_file.is_file() or source_file.is_symlink():
            continue
        destination = target / relative_destination / source_file.relative_to(source)
        if destination.exists():
            skipped += 1
            continue
        if not dry_run:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_file, destination)
        copied += 1
    return copied, skipped


def copy_file(relative_source: str, relative_destination: str, target: Path, dry_run: bool) -> tuple[int, int]:
    source = ROOT / relative_source
    if not source.is_file():
        raise FileNotFoundError(f"Required kit file is missing: {source}")
    destination = target / relative_destination
    if destination.exists():
        return 0, 1
    if not dry_run:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
    return 1, 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=Path("."), help="Existing application repository (default: current directory)")
    parser.add_argument("--dry-run", action="store_true", help="List the number of planned additions without writing files")
    args = parser.parse_args()
    target = args.target.expanduser().resolve()
    if not target.is_dir():
        parser.error(f"target must be an existing directory: {target}")

    copied = skipped = 0
    try:
        for source, destination in TREE_COPIES:
            added, existing = copy_tree(source, destination, target, args.dry_run)
            copied += added
            skipped += existing
        for source, destination in FILE_COPIES:
            added, existing = copy_file(source, destination, target, args.dry_run)
            copied += added
            skipped += existing
    except FileNotFoundError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2

    for name, content in (("VIBE-KIT.md", PROJECT_ENTRYPOINT), ("AGENTS.md", PROJECT_AGENTS)):
        destination = target / name
        if destination.exists():
            print(f"Preserved existing {name}; reconcile it with VIBE-KIT.md manually if needed.")
            skipped += 1
        else:
            if not args.dry_run:
                destination.write_text(content, encoding="utf-8")
            copied += 1

    # Create app-specific working documents from starter prompts, without replacing prior work.
    template_root = ROOT / "starter" / "project-docs"
    for template in sorted(template_root.glob("*.md")):
        destination = target / "docs" / template.name
        if destination.exists():
            skipped += 1
            continue
        if not args.dry_run:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(template, destination)
        copied += 1

    action = "Would add" if args.dry_run else "Added"
    print(f"{action} {copied} files to {target}; left {skipped} existing files unchanged.")
    print("The full skill library is available for discovery; coding agents should load only skills relevant to each task.")
    if args.dry_run:
        print("Dry run only: no files were written.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
