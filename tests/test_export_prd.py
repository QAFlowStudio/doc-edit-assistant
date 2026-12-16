from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile
from bs4 import BeautifulSoup
from docx import Document
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
EXPORTER = ROOT / "scripts" / "export_prd.py"
FIXTURE = ROOT / "tests" / "fixtures" / "sample-prd.md"
EXPECTED = "多格式导出"

class ExportPrdTests(unittest.TestCase):
    def run_export(self, style):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        output = Path(temp.name)
        subprocess.run([sys.executable, str(EXPORTER), str(FIXTURE), "--out-dir", str(output), "--style", style],
            check=True, capture_output=True, text=True)
        return output

    def test_internet_style_exports_three_real_formats(self):
        self.assert_all_formats(self.run_export("internet"), "internet")

    def test_government_style_exports_three_real_formats(self):
        self.assert_all_formats(self.run_export("government"), "government")

    def assert_all_formats(self, output, style):
        docx_path, pdf_path, html_path = (output / "sample-prd.docx", output / "sample-prd.pdf", output / "sample-prd.html")
        for path in (docx_path, pdf_path, html_path):
            self.assertTrue(path.is_file(), f"missing {path.name}")
            self.assertGreater(path.stat().st_size, 500, f"empty {path.name}")
        with zipfile.ZipFile(docx_path) as package:
            self.assertIn("word/document.xml", package.namelist())
        word = Document(docx_path)
        word_text = "\n".join(p.text for p in word.paragraphs)
        word_text += "\n" + "\n".join(cell.text for table in word.tables for row in table.rows for cell in row.cells)
        self.assertIn(EXPECTED, word_text)
        self.assertIn("需求目标", word_text)
        self.assertIn("同一份主稿生成三种格式", word_text)
        self.assertEqual(word.styles["Normal"].font.size.pt, 16 if style == "government" else 12)
        self.assertAlmostEqual(word.sections[0].left_margin.cm, 2.8 if style == "government" else 3.17, places=1)
        pdf = PdfReader(str(pdf_path))
        pdf_text = "\n".join(page.extract_text() or "" for page in pdf.pages)
        self.assertIn(EXPECTED, pdf_text)
        self.assertIn("需求目标", pdf_text)
        self.assertIn("同一份主稿生成三种格式", pdf_text)
        soup = BeautifulSoup(html_path.read_text(encoding="utf-8"), "html.parser")
        self.assertEqual(soup.html.get("lang"), "zh-CN")
        self.assertEqual(soup.body.get("data-style"), style)
        self.assertIsNotNone(soup.find("main"))
        self.assertIsNotNone(soup.find("h1"))
        self.assertIsNotNone(soup.find("table"))
        self.assertIn(EXPECTED, soup.get_text())
        self.assertIsNotNone(soup.find("meta", attrs={"name": "viewport"}))

if __name__ == "__main__":
    unittest.main()
