#!/usr/bin/env python3
"""Build .agents/skills/README.md from local SKILL.md metadata."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = ROOT / ".agents" / "skills"
TERM_NAMES = set("""
race-conditions deadlocks database-transactions acid-properties isolation-levels optimistic-locking pessimistic-locking connection-pooling n-plus-one-queries database-indexes query-optimization explain-analyze foreign-key-constraints unique-constraints database-migrations zero-downtime-migrations read-replicas replication-lag database-sharding partitioning cache-invalidation redis-eviction cache-stampedes distributed-caching idempotency retry-mechanisms exponential-backoff jitter circuit-breakers rate-limiting load-balancing horizontal-scaling vertical-scaling reverse-proxies message-queues dead-letter-queues background-workers job-scheduling event-driven-architecture webhook-verification webhook-retries eventual-consistency distributed-transactions outbox-pattern cqrs event-sourcing backpressure graceful-shutdown health-checks distributed-tracing
""".split())

CHECKLIST_COVERAGE = [
    ("Idempotency Keys", ["idempotency"]),
    ("Rate Limiting", ["rate-limiting"]),
    ("Reverse Proxies", ["reverse-proxies"]),
    ("Connection Pooling", ["connection-pooling"]),
    ("N+1 Queries", ["n-plus-one-queries"]),
    ("Caching Strategies", ["distributed-caching", "cache-invalidation", "cache-stampedes"]),
    ("Cache Invalidation", ["cache-invalidation"]),
    ("Load Balancing", ["load-balancing"]),
    ("API Gateways", ["reverse-proxies", "rate-limiting"]),
    ("Timeouts", ["api-integrator", "backend-engineering"]),
    ("Retries", ["retry-mechanisms", "webhook-retries"]),
    ("Exponential Backoff", ["exponential-backoff", "jitter"]),
    ("Circuit Breakers", ["circuit-breakers"]),
    ("Race Conditions", ["race-conditions", "optimistic-locking", "pessimistic-locking", "isolation-levels"]),
    ("Deadlocks", ["deadlocks"]),
    ("Memory Leaks", ["frontend-engineering", "backend-engineering"]),
    ("Webhooks", ["webhook-verification", "webhook-retries"]),
    ("CORS", ["backend-engineering", "frontend-engineering"]),
    ("Secrets Management", ["security-and-secrets", "api-integrator", "devops-delivery"]),
]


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

available_names = {name for name, _ in skills}
missing_coverage_skills = sorted(
    {name for _, names in CHECKLIST_COVERAGE for name in names if name not in available_names}
)
if missing_coverage_skills:
    raise ValueError("Checklist coverage references missing skills: " + ", ".join(missing_coverage_skills))

lines = [
    "# Skill catalog",
    "",
    "Each skill is a repository-local Agent Skills package: a directory containing a standard `SKILL.md` with concise instructions. Skills are agent guidance, not executable software. If your coding tool does not discover `.agents/skills/` automatically, open the specific skill file explicitly. Tool-specific setup and the full-kit installer are described in [agent onboarding](../../docs/agent-onboarding.md).",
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
lines += ["", "## Checklist coverage", ""]
for topic, names in CHECKLIST_COVERAGE:
    links = ", ".join(f"[`{name}`]({name}/SKILL.md)" for name in names)
    lines.append(f"- **{topic}** — {links}")
lines += [
    "",
    "## Install and discovery",
    "",
    "The canonical source is `.agents/skills/`; the generated `.claude/skills/` mirror is included for compatible tools. Use `python3 scripts/install_kit.py --target /path/to/app --dry-run` to preview copying the full library and project-doc starter files into an app. Run without `--dry-run` to copy only missing files. See [agent onboarding](../../docs/agent-onboarding.md) for per-tool setup, private-repository access, and Lovable's ZIP workflow. Discovery conventions can change; check the current official docs for the tool and explicitly open a `SKILL.md` when automatic discovery is uncertain.",
    "",
]
output = SKILL_ROOT / "README.md"
output.write_text("\n".join(lines), encoding="utf-8")
print(f"Indexed {len(skills)} skills and {len(CHECKLIST_COVERAGE)} checklist topics in {output}")
