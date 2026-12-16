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
            if archive_name == "prd-design-assistant-codearts-agent.zip":
                self.assertLessEqual(output.stat().st_size, 5 * 1024 * 1024)
            with ZipFile(output) as archive:
                names = set(archive.namelist())
                prefix = "prd-design-assistant/"
                skill_text = archive.read(prefix + "SKILL.md").decode("utf-8")
            for required in (
                "SKILL.md",
                "requirements-export.txt",
                "scripts/export_prd.py",
                "references/host-runtime-compatibility.md",
                "references/three-round-interaction.md",
                "templates/standard-requirement.md",
            ):
                self.assertIn(prefix + required, names)
            self.assertIn("name: prd-design-assistant", skill_text)
            self.assertIn("description:", skill_text)
            self.assertIn("version: 1.9.0", skill_text)
            self.assertFalse(any(name.startswith(prefix + "tests/") for name in names))
            self.assertFalse(any(name.startswith(prefix + ".github/") for name in names))
            self.assertTrue(install_root)

    def test_install_guide_covers_official_host_install_paths(self):
        content = (ROOT / "INSTALL.md").read_text(encoding="utf-8")
        for marker in (
            "Codex",
            ".agents/skills/prd-design-assistant/",
            "Claude Code",
            ".claude/skills/prd-design-assistant/",
            "WorkBuddy",
            "prd-design-assistant-workbuddy.zip",
            "DeepSeek Harness",
            ".dsh/skills/",
            "CodeBuddy Code",
            ".codebuddy/skills/prd-design-assistant/",
            "Huawei CodeArts Agent",
            "npx skills add https://github.com/QAFlowStudio/prd-design-assistant --skill prd-design-assistant -a codearts-agent",
            "官方规范核对清单",
        ):
            self.assertIn(marker, content)

    def test_deepseek_harness_package(self):
        self._assert_package(
            "package_deepseek_harness_skill.py",
            "prd-design-assistant-deepseek-harness.zip",
            ".dsh/skills/",
        )

    def test_codearts_agent_package(self):
        self._assert_package(
            "package_codearts_agent_skill.py",
            "prd-design-assistant-codearts-agent.zip",
            ".codeartsdoer/skills/",
        )

    def test_codebuddy_package(self):
        self._assert_package(
            "package_codebuddy_skill.py",
            "prd-design-assistant-codebuddy.zip",
            ".codebuddy/skills/",
        )


if __name__ == "__main__":
    unittest.main()
