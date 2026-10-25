#!/usr/bin/env python3
"""Package one repository skill as a small SKILL.md ZIP for import elsewhere."""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / ".agents" / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", help="Skill directory name, for example ui-ux-quality")
    parser.add_argument("--output", required=True, type=Path, help="Destination .zip path (do not commit generated archives)")
    args = parser.parse_args()

    if not NAME_RE.fullmatch(args.skill):
        parser.error("skill name must use lowercase letters, numbers, and single hyphens")

    skill_file = SKILL_ROOT / args.skill / "SKILL.md"
    if not skill_file.is_file():
        parser.error(f"unknown skill or missing SKILL.md: {args.skill}")

    text = skill_file.read_text(encoding="utf-8")
    if not text.startswith("---\n") or not re.search(rf"^name:\s*{re.escape(args.skill)}\s*$", text, re.M):
        parser.error(f"invalid SKILL.md frontmatter for {args.skill}")

    output = args.output.expanduser().resolve()
    if output.suffix.lower() != ".zip":
        parser.error("output path must end in .zip")
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.write(skill_file, arcname="SKILL.md")

    print(f"Created {output} (SKILL.md only). Related kit references are not bundled.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
