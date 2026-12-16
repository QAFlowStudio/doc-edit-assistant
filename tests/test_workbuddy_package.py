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
            output = Path(temp) / "doc-edit-assistant-workbuddy.zip"
            subprocess.run(
                [sys.executable, str(PACKAGER), "--output", str(output)],
                check=True, capture_output=True, text=True,
            )
            self.assertTrue(output.is_file())
            with ZipFile(output) as archive:
                names = set(archive.namelist())
                skill_text = archive.read("doc-edit-assistant/SKILL.md").decode("utf-8")
            prefix = "doc-edit-assistant/"
            for required in (
                "SKILL.md",
                "requirements-export.txt",
                "scripts/export_prd.py",
                "references/host-runtime-compatibility.md",
                "references/three-round-interaction.md",
                "references/document-type-routing.md",
                "references/document-workflow-adaptation.md",
                "references/document-delivery-preferences.md",
                "references/technical-solution-routing.md",
                "references/test-report-routing.md",
                "templates/standard-requirement.md",
                "templates/technical-solution/L0-technical-change.md",
                "templates/technical-solution/L1-lightweight-solution.md",
                "templates/technical-solution/L2-standard-solution.md",
                "templates/technical-solution/L3-architecture-design.md",
                "templates/test-report/L0-test-record.md",
                "templates/test-report/L1-brief-report.md",
                "templates/test-report/L2-standard-report.md",
                "templates/test-report/L3-comprehensive-report.md",
            ):
                self.assertIn(prefix + required, names)
            for metadata in ("display_name: 文档编辑助手", "description_zh:", "version: 2.1.0", "author: QAFlowStudio"):
                self.assertIn(metadata, skill_text)
            self.assertFalse(any(name.startswith(prefix + "tests/") for name in names))
            self.assertFalse(any(name.startswith(prefix + ".github/") for name in names))


if __name__ == "__main__":
    unittest.main()
