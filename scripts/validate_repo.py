#!/usr/bin/env python3
"""Validate the required structure of the Vibe Coder Full-Stack Kit."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
TERM_SKILLS = """
race-conditions deadlocks database-transactions acid-properties isolation-levels optimistic-locking pessimistic-locking connection-pooling n-plus-one-queries database-indexes query-optimization explain-analyze foreign-key-constraints unique-constraints database-migrations zero-downtime-migrations read-replicas replication-lag database-sharding partitioning cache-invalidation redis-eviction cache-stampedes distributed-caching idempotency retry-mechanisms exponential-backoff jitter circuit-breakers rate-limiting load-balancing horizontal-scaling vertical-scaling reverse-proxies message-queues dead-letter-queues background-workers job-scheduling event-driven-architecture webhook-verification webhook-retries eventual-consistency distributed-transactions outbox-pattern cqrs event-sourcing backpressure graceful-shutdown health-checks distributed-tracing
""".split()
FOUNDATION_SKILLS = """
vibe-project-builder requirements-planner system-architecture ui-ux-quality frontend-engineering backend-engineering database-design api-integrator test-and-adversary security-and-secrets devops-delivery cloudflare-deployment discord-bot-builder mcp-server-builder
""".split()
REQUIRED_FILES = [
    "README.md", "AGENTS.md", "CLAUDE.md", ".github/copilot-instructions.md",
    "docs/agent-onboarding.md", "education/course/build-and-deploy.md",
    "education/course/index.md", "education/course/session-1.md",
    "education/course/session-2.md", "education/course/session-3.md",
    "education/glossary/distributed-systems-and-data.md",
    "education/checklists/ai-task-loop.md", "education/checklists/ui-quality-20.md",
    "education/sources.md", "starter/README.md", "docs/PRD.md",
    "docs/architecture/system-overview.md", "docs/design/ui-ux-principles.md",
    "docs/api/integration-contracts.md", "docs/security/secrets.md",
    "docs/testing/strategy.md", "docs/devops/README.md",
    "docs/project-memory.md", "examples/discord-bot/README.md",
    "examples/discord-bot/cli.js", "examples/discord-bot/test/command.e2e.test.js",
    "examples/mcp-server/README.md", "examples/mcp-server/tests/test_server_integration.py",
    "education/README.md", "education/diagrams/README.md",
    "education/diagrams/software-delivery-loop.png",
    "education/diagrams/mcp-local-architecture.png",
    "scripts/sync_skills.py", "scripts/install_kit.py", "scripts/package_skill.py",
    "scripts/test_install_kit.py", "scripts/test_package_skill.py",
    "starter/project-docs/requirements.md", "starter/project-docs/architecture.md",
    "starter/project-docs/design.md", "starter/project-docs/api.md",
    "starter/project-docs/testing.md", "starter/project-docs/security.md",
    "starter/project-docs/devops.md", "starter/project-docs/memory.md",
    "LICENSE-NOTICE.md",
]
CHECKLIST_TOPICS = [
    "Idempotency Keys", "Rate Limiting", "Reverse Proxies", "Connection Pooling",
    "N+1 Queries", "Caching Strategies", "Cache Invalidation", "Load Balancing",
    "API Gateways", "Timeouts", "Retries", "Exponential Backoff", "Circuit Breakers",
    "Race Conditions", "Deadlocks", "Memory Leaks", "Webhooks", "CORS", "Secrets Management",
]

def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)

missing = [rel for rel in REQUIRED_FILES if not (ROOT / rel).is_file()]
if missing:
    fail("missing required files: " + ", ".join(missing))

expected = set(TERM_SKILLS + FOUNDATION_SKILLS)
skill_root = ROOT / ".agents" / "skills"
actual_dirs = {p.name for p in skill_root.iterdir() if p.is_dir()} if skill_root.exists() else set()
missing_skills = sorted(expected - actual_dirs)
extra_skills = sorted(actual_dirs - expected)
if missing_skills or extra_skills:
    fail(f"skill directory mismatch; missing={missing_skills}; extra={extra_skills}")

for name in sorted(expected):
    skill_file = skill_root / name / "SKILL.md"
    if not skill_file.is_file():
        fail(f"{name}: missing SKILL.md")
    text = skill_file.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(f"{name}: missing YAML frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        fail(f"{name}: unclosed YAML frontmatter")
    front = parts[1]
    name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", front, re.M)
    desc_match = re.search(r"^description:\s*(.+?)\s*$", front, re.M)
    if not name_match or name_match.group(1) != name:
        fail(f"{name}: frontmatter name does not match directory")
    if not desc_match or not desc_match.group(1).strip(" '\\\""):
        fail(f"{name}: missing description")
    if len(text.splitlines()) >= 500:
        fail(f"{name}: SKILL.md must be under 500 lines")
    if re.search(r"TODO|\[insert|<your |placeholder", text, re.I):
        fail(f"{name}: unresolved template placeholder")

# Ensure the checked-in Claude/Cline-compatible copies match canonical skills.
mirror_root = ROOT / ".claude" / "skills"
for name in sorted(expected):
    canonical = skill_root / name
    mirror = mirror_root / name
    if not mirror.is_dir():
        fail(f"{name}: missing generated .claude/skills mirror")
    canonical_files = {p.relative_to(canonical) for p in canonical.rglob("*") if p.is_file()}
    mirror_files = {p.relative_to(mirror) for p in mirror.rglob("*") if p.is_file()}
    if canonical_files != mirror_files:
        fail(f"{name}: canonical and .claude mirror file lists differ")
    for relative in canonical_files:
        if (canonical / relative).read_bytes() != (mirror / relative).read_bytes():
            fail(f"{name}: canonical and .claude mirror differ at {relative}")

catalog_text = (skill_root / "README.md").read_text(encoding="utf-8").casefold()
missing_catalog_topics = [topic for topic in CHECKLIST_TOPICS if topic.casefold() not in catalog_text]
if missing_catalog_topics:
    fail("skills catalog is missing checklist topics: " + ", ".join(missing_catalog_topics))

# Catch malformed Markdown links that point to missing local files. External links are left alone.
link_errors = []
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    text = md.read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
        target = target.strip().split("#", 1)[0]
        if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("mailto:"):
            continue
        path = (md.parent / target).resolve()
        try:
            path.relative_to(ROOT.resolve())
        except ValueError:
            link_errors.append(f"{md.relative_to(ROOT)}: link escapes repo: {target}")
            continue
        if not path.exists():
            link_errors.append(f"{md.relative_to(ROOT)}: missing local link: {target}")
if link_errors:
    fail("broken local Markdown links:\n  " + "\n  ".join(link_errors))

print(f"PASS: {len(REQUIRED_FILES)} required files, {len(expected)} Agent Skills, {len(CHECKLIST_TOPICS)} checklist topics, generated mirrors, and local Markdown links verified.")
print("Note: this structural check does not establish correctness, security, accessibility, or production readiness.")
