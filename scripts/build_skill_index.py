#!/usr/bin/env python3
"""Build .agents/skills/README.md from local SKILL.md metadata."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / ".agents" / "skills"
TERM_NAMES = set("""
race-conditions deadlocks database-transactions acid-properties isolation-levels optimistic-locking pessimistic-locking connection-pooling n-plus-one-queries database-indexes query-optimization explain-analyze foreign-key-constraints unique-constraints database-migrations zero-downtime-migrations read-replicas replication-lag database-sharding partitioning cache-invalidation redis-eviction cache-stampedes distributed-caching idempotency retry-mechanisms exponential-backoff jitter circuit-breakers rate-limiting load-balancing horizontal-scaling vertical-scaling reverse-proxies message-queues dead-letter-queues background-workers job-scheduling event-driven-architecture webhook-verification webhook-retries eventual-consistency distributed-transactions outbox-pattern cqrs event-sourcing backpressure graceful-shutdown health-checks distributed-tracing
""".split())

def metadata(path: Path):
    text = path.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError(f"Invalid frontmatter: {path}")
    values = {}
    for line in parts[1].splitlines():
        key, separator, value = line.partition(":")
        if separator:
            values[key.strip()] = value.strip().strip("\"").strip("'")
    name = values.get("name", "")
    description = values.get("description", "")
    if not name or not description:
        raise ValueError(f"Missing name/description: {path}")
    return name, description

skills = []
for path in sorted(SKILL_ROOT.glob("*/SKILL.md")):
    name, description = metadata(path)
    skills.append((name, description))

lines = [
    "# Skill catalog",
    "",
    "Each skill is a repository-local Agent Skills package: a directory containing a standard `SKILL.md` with concise instructions. Skills are agent guidance, not executable software. If your coding tool does not discover `.agents/skills/` automatically, open the specific skill file explicitly.",
    "",
    "## Project workflow and software delivery",
    "",
]
for name, description in skills:
    if name not in TERM_NAMES:
        lines.append(f"- [`{name}`]({name}/SKILL.md) — {description}")
lines += ["", "## Engineering term skills", ""]
for name, description in skills:
    if name in TERM_NAMES:
        lines.append(f"- [`{name}`]({name}/SKILL.md) — {description}")
lines += [
    "",
    "## Install/discovery notes",
    "",
    "The canonical source is this repository's `.agents/skills/` directory. Repository instructions in [`AGENTS.md`](../../AGENTS.md) and [`CLAUDE.md`](../../CLAUDE.md) point agents to the relevant skill. Discovery conventions vary across agent tools and can change; check the current official docs for your tool. Avoid copying every skill into a project when only a few are relevant.",
    "",
]
output = SKILL_ROOT / "README.md"
output.write_text("\n".join(lines), encoding="utf-8")
print(f"Indexed {len(skills)} skills in {output}")
