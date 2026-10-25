import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "package_skill.py"


class PackageSkillTests(unittest.TestCase):
    def test_packages_one_valid_skill(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "ui-ux-quality.zip"
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "ui-ux-quality", "--output", str(output)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            with zipfile.ZipFile(output) as archive:
                self.assertEqual(archive.namelist(), ["SKILL.md"])
                text = archive.read("SKILL.md").decode("utf-8")
                self.assertIn("name: ui-ux-quality", text)
                self.assertIn("# UI/UX Quality", text)

    def test_rejects_unknown_skill_without_creating_archive(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "missing.zip"
            result = subprocess.run(
                [sys.executable, str(SCRIPT), "not-a-skill", "--output", str(output)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("unknown skill", result.stderr)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
