# Claude Code project entry point

Read [`AGENTS.md`](AGENTS.md) before changing files. It contains the shared coding, security, testing, and review rules.

Claude Code discovers repository skills in `.claude/skills/`. These folders are generated copies of the canonical `.agents/skills/` packages; do not edit the mirror directly. Cline also documents `.claude/skills/` as a compatible project skill location. After changing canonical skills, run `python3 scripts/sync_skills.py` and include both locations in the same commit.

Select a skill relevant to the current task; Claude may load it automatically when its description matches, or you may invoke it directly. Confirm that its instructions were actually applied. Skills are guidance, not executable code. See `.agents/skills/README.md` for the full catalog and `docs/agent-onboarding.md` for other coding tools.
