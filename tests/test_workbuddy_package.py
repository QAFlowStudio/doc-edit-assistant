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
            self.assertFalse(any(name.startswith(prefix + "tests/") for name in names))
            self.assertFalse(any(name.startswith(prefix + ".github/") for name in names))


if __name__ == "__main__":
    unittest.main()
