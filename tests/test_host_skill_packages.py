import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class HostSkillPackageTests(unittest.TestCase):
    def _assert_package(self, script_name, archive_name, install_root):
        packager = ROOT / "scripts" / script_name
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / archive_name
            subprocess.run(
                [sys.executable, str(packager), "--output", str(output)],
                check=True, capture_output=True, text=True,
            )
            self.assertTrue(output.is_file())
            if archive_name == "doc-edit-assistant-codearts-agent.zip":
                self.assertLessEqual(output.stat().st_size, 5 * 1024 * 1024)
            with ZipFile(output) as archive:
                names = set(archive.namelist())
                prefix = "doc-edit-assistant/"
                skill_text = archive.read(prefix + "SKILL.md").decode("utf-8")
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
            self.assertIn("name: doc-edit-assistant", skill_text)
            self.assertIn("description:", skill_text)
            self.assertIn("version: 2.1.0", skill_text)
            self.assertFalse(any(name.startswith(prefix + "tests/") for name in names))
            self.assertFalse(any(name.startswith(prefix + ".github/") for name in names))
            self.assertTrue(install_root)

    def test_install_guide_covers_official_host_install_paths(self):
        content = (ROOT / "INSTALL.md").read_text(encoding="utf-8")
        for marker in (
            "Codex",
            ".agents/skills/doc-edit-assistant/",
            "Claude Code",
            ".claude/skills/doc-edit-assistant/",
            "WorkBuddy",
            "doc-edit-assistant-workbuddy.zip",
            "DeepSeek Harness",
            ".dsh/skills/",
            "CodeBuddy Code",
            ".codebuddy/skills/doc-edit-assistant/",
            "Huawei CodeArts Agent",
            "npx skills add https://github.com/QAFlowStudio/doc-edit-assistant --skill doc-edit-assistant -a codearts-agent",
            "官方规范核对清单",
        ):
            self.assertIn(marker, content)

    def test_deepseek_harness_package(self):
        self._assert_package(
            "package_deepseek_harness_skill.py",
            "doc-edit-assistant-deepseek-harness.zip",
            ".dsh/skills/",
        )

    def test_codearts_agent_package(self):
        self._assert_package(
            "package_codearts_agent_skill.py",
            "doc-edit-assistant-codearts-agent.zip",
            ".codeartsdoer/skills/",
        )

    def test_codebuddy_package(self):
        self._assert_package(
            "package_codebuddy_skill.py",
            "doc-edit-assistant-codebuddy.zip",
            ".codebuddy/skills/",
        )


if __name__ == "__main__":
    unittest.main()
