import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PACKAGER = ROOT / "scripts" / "package_workbuddy_skill.py"


class WorkBuddyPackageTests(unittest.TestCase):
    def test_package_contains_skill_runtime_and_resources(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "prd-design-assistant-workbuddy.zip"
            subprocess.run(
                [sys.executable, str(PACKAGER), "--output", str(output)],
                check=True, capture_output=True, text=True,
            )
            self.assertTrue(output.is_file())
            with ZipFile(output) as archive:
                names = set(archive.namelist())
                skill_text = archive.read("prd-design-assistant/SKILL.md").decode("utf-8")
            prefix = "prd-design-assistant/"
            for required in (
                "SKILL.md",
                "requirements-export.txt",
                "scripts/export_prd.py",
                "references/host-runtime-compatibility.md",
                "references/three-round-interaction.md",
                "templates/standard-requirement.md",
            ):
                self.assertIn(prefix + required, names)
            for metadata in ("display_name: PRD 需求设计助手", "description_zh:", "version: 1.8.0", "author: QAFlowStudio"):
                self.assertIn(metadata, skill_text)
            self.assertFalse(any(name.startswith(prefix + "tests/") for name in names))
            self.assertFalse(any(name.startswith(prefix + ".github/") for name in names))


if __name__ == "__main__":
    unittest.main()
