import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "install_kit.py"


class InstallKitTests(unittest.TestCase):
    def test_installs_full_kit_and_preserves_existing_files(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "app"
            (target / "docs").mkdir(parents=True)
            (target / "AGENTS.md").write_text("app-specific instructions\n", encoding="utf-8")
            (target / "docs" / "design.md").write_text("existing design\n", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--target", str(target)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual((target / "AGENTS.md").read_text(encoding="utf-8"), "app-specific instructions\n")
            self.assertEqual((target / "docs" / "design.md").read_text(encoding="utf-8"), "existing design\n")
            self.assertTrue((target / "VIBE-KIT.md").is_file())
            self.assertTrue((target / ".agents" / "skills" / "cloudflare-deployment" / "SKILL.md").is_file())
            for skill in ("frontend-engineering", "backend-engineering", "database-design"):
                self.assertTrue((target / ".agents" / "skills" / skill / "SKILL.md").is_file(), skill)
            self.assertTrue((target / ".claude" / "skills" / "cloudflare-deployment" / "SKILL.md").is_file())
            self.assertEqual(len(list((target / ".agents" / "skills").glob("*/SKILL.md"))), 64)
            self.assertTrue((target / ".vibe-kit" / "docs" / "architecture" / "system-overview.md").is_file())
            for name in ("requirements", "architecture", "design", "api", "testing", "security", "devops", "memory"):
                self.assertTrue((target / "docs" / f"{name}.md").is_file(), name)

            rerun = subprocess.run(
                [sys.executable, str(SCRIPT), "--target", str(target)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(rerun.returncode, 0, rerun.stderr)
            self.assertIn("left", rerun.stdout)
            self.assertEqual((target / "AGENTS.md").read_text(encoding="utf-8"), "app-specific instructions\n")

    def test_dry_run_does_not_write_files(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "app"
            target.mkdir()
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "--target", str(target), "--dry-run"],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Dry run only", result.stdout)
            self.assertFalse((target / "VIBE-KIT.md").exists())
            self.assertFalse((target / ".agents" / "skills").exists())


if __name__ == "__main__":
    unittest.main()
