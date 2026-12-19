import importlib.util
from pathlib import Path
import subprocess
import shutil
import sys
import tempfile
import unittest
import zipfile
from PIL import Image
from bs4 import BeautifulSoup
from docx import Document
from docx.shared import Cm
from pypdf import PdfReader
from pypdf.generic import ContentStream

ROOT = Path(__file__).resolve().parents[1]
EXPORTER = ROOT / "scripts" / "export_prd.py"
FIXTURE = ROOT / "tests" / "fixtures" / "sample-prd.md"
EXPECTED = "多格式导出"
EXPORTER_SPEC = importlib.util.spec_from_file_location("export_prd", EXPORTER)
EXPORTER_MODULE = importlib.util.module_from_spec(EXPORTER_SPEC)
EXPORTER_SPEC.loader.exec_module(EXPORTER_MODULE)

class ExportPrdTests(unittest.TestCase):
    def run_export(self, style):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        output = Path(temp.name)
        source = output / "sample-prd.md"
        shutil.copyfile(FIXTURE, source)
        Image.new("RGB", (16, 16), "white").save(output / "asset.png")
        subprocess.run([sys.executable, str(EXPORTER), str(source), "--out-dir", str(output), "--style", style],
            check=True, capture_output=True, text=True)
        return output

    def test_export_metadata_uses_the_actual_document_title(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source.md"
            source.write_text("# 技术方案评审\n\n方案说明。\n", encoding="utf-8")
            output = root / "out"
            subprocess.run(
                [sys.executable, str(EXPORTER), str(source),
                 "--out-dir", str(output), "--formats", "docx,pdf,html"],
                check=True, capture_output=True, text=True,
            )
            word = Document(output / "source.docx")
            self.assertEqual(word.core_properties.title, "技术方案评审")
            pdf = PdfReader(str(output / "source.pdf"))
            self.assertEqual(pdf.metadata.title, "技术方案评审")
            html_soup = BeautifulSoup((output / "source.html").read_text(encoding="utf-8"), "html.parser")
            self.assertEqual(html_soup.title.get_text(), "技术方案评审")

    def test_internet_style_exports_three_real_formats(self):
        self.assert_all_formats(self.run_export("internet"), "internet")

    def test_government_style_exports_three_real_formats(self):
        self.assert_all_formats(self.run_export("government"), "government")

    def test_local_image_is_embedded_in_docx_and_external_link_is_clickable(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            Image.new("RGB", (16, 16), "white").save(root / "asset.png")
            source = root / "source.md"
            source.write_text(
                "# 素材验证\n\n中文调用链：`Web 客户端 → 登录 API → 认证服务 → 会话服务`\n\n```text\n受保护访问：Web 客户端 → 业务 API → 会话服务 → 业务处理\n```\n\n[外部链接](https://example.com/target)\n\n![本地图片](asset.png)\n",
                encoding="utf-8",
            )
            output = root / "out"
            subprocess.run(
                [sys.executable, str(EXPORTER), str(source), "--out-dir", str(output), "--formats", "docx,pdf,html"],
                check=True, capture_output=True, text=True,
            )
            word = Document(output / "source.docx")
            docx_text = "\n".join(p.text for p in word.paragraphs)
            self.assertIn("Web 客户端 → 登录 API → 认证服务 → 会话服务", docx_text)
            self.assertIn("受保护访问：Web 客户端 → 业务 API → 会话服务 → 业务处理", docx_text)
            pdf_text = "\n".join(page.extract_text() or "" for page in PdfReader(str(output / "source.pdf")).pages)
            self.assertIn("Web 客户端", pdf_text)
            self.assertIn("受保护访问", pdf_text)
            with zipfile.ZipFile(output / "source.docx") as package:
                media = [name for name in package.namelist() if name.startswith("word/media/")]
                self.assertTrue(media, "local image binary must be embedded")
                rels = package.read("word/_rels/document.xml.rels").decode("utf-8")
                self.assertIn("https://example.com/target", rels)
            pdf_links = PdfReader(str(output / "source.pdf")).pages[0].get("/Annots", [])
            self.assertTrue(any("https://example.com/target" in str(item.get_object().get("/A", {}).get("/URI", "")) for item in pdf_links),
                "PDF external hyperlinks must remain clickable")

    def test_invalid_and_traversal_images_fall_back_without_aborting_export(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source_dir = root / "source"
            source_dir.mkdir()
            self.assertIsNone(
                EXPORTER_MODULE.resolve_local_asset("http://[::1", source_dir),
                "malformed IPv6 URL must fail closed",
            )
            Image.new("RGB", (16, 16), "white").save(root / "outside.png")
            (source_dir / "linked.png").symlink_to(root / "outside.png")
            (source_dir / "loop.png").symlink_to(source_dir / "loop.png")
            (source_dir / "broken.png").write_bytes(b"not-a-real-image")
            source = source_dir / "source.md"
            source.write_text(
                "# 图片边界验证\n\n![越界图片](../outside.png)\n\n![符号链接越界图片](linked.png)\n\n![循环符号链接](loop.png)\n\n![损坏图片](broken.png)\n\n![格式错误地址](http://[::1)\n",
                encoding="utf-8",
            )
            output = root / "out"
            subprocess.run(
                [sys.executable, str(EXPORTER), str(source), "--out-dir", str(output), "--formats", "docx,pdf,html"],
                check=True, capture_output=True, text=True,
            )
            word = Document(output / "source.docx")
            text = "\n".join(paragraph.text for paragraph in word.paragraphs)
            self.assertIn("图片：越界图片", text)
            self.assertIn("../outside.png", text)
            self.assertIn("图片：符号链接越界图片", text)
            self.assertIn("linked.png", text)
            self.assertIn("图片：循环符号链接", text)
            self.assertIn("loop.png", text)
            self.assertIn("图片：损坏图片", text)
            self.assertIn("broken.png", text)
            with zipfile.ZipFile(output / "source.docx") as package:
                media = [name for name in package.namelist() if name.startswith("word/media/")]
                self.assertEqual(media, [], "untrusted or unreadable images must not be embedded")
            html_soup = BeautifulSoup((output / "source.html").read_text(encoding="utf-8"), "html.parser")
            malformed_url_image = html_soup.find("img", alt="格式错误地址")
            self.assertIsNotNone(malformed_url_image, "malformed external URL must remain a parsed image reference")
            self.assertEqual(malformed_url_image.get("src"), "http://%5B::1")
            pdf = PdfReader(str(output / "source.pdf"))
            self.assertEqual(
                [image for page in pdf.pages for image in page.images], [],
                "untrusted or unreadable images must not be embedded in PDF",
            )
            pdf_text = "\n".join(page.extract_text() or "" for page in pdf.pages)
            self.assertIn("图片：越界图片", pdf_text)
            self.assertIn("../outside.png", pdf_text)
            self.assertIn("图片：符号链接越界图片", pdf_text)
            self.assertIn("linked.png", pdf_text)
            self.assertIn("图片：循环符号链接", pdf_text)
            self.assertIn("loop.png", pdf_text)
            self.assertIn("图片：损坏图片", pdf_text)
            self.assertIn("图片：格式错误地址", pdf_text)
            self.assertIn("broken.png", pdf_text)

    def test_table_images_fit_cells_and_preserve_alt_text_across_formats(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            Image.new("RGB", (1600, 800), "blue").save(root / "wide.png")
            source = root / "table-image.md"
            source.write_text(
                "# 表格图片验证\n\n"
                "| 素材 | 说明 |\n|---|---|\n"
                "| ![表格截图](wide.png) | 表格内图片应受单元格宽度约束 |\n",
                encoding="utf-8",
            )
            output = root / "out"
            result = subprocess.run(
                [sys.executable, str(EXPORTER), str(source), "--out-dir", str(output),
                 "--formats", "docx,pdf,html"],
                check=False, capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            word = Document(output / "table-image.docx")
            self.assertEqual(len(word.inline_shapes), 1)
            self.assertLessEqual(word.inline_shapes[0].width, Cm(7.5))
            with zipfile.ZipFile(output / "table-image.docx") as package:
                xml = package.read("word/document.xml").decode("utf-8")
                self.assertIn('descr="表格截图"', xml)
            pdf = PdfReader(str(output / "table-image.pdf"))
            self.assertEqual(sum(len(page.images) for page in pdf.pages), 1)
            html_soup = BeautifulSoup((output / "table-image.html").read_text(encoding="utf-8"), "html.parser")
            image = html_soup.find("img", alt="表格截图")
            self.assertIsNotNone(image)
            self.assertEqual(image.get("src"), "wide.png")

    def test_task_lists_and_long_tables_preserve_semantics_across_formats(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            rows = "\n".join(
                f"| 字段{i} | 这是用于验证长表格分页和表头重复的内容，第{i}行 |"
                for i in range(1, 46)
            )
            source = root / "complex.md"
            source.write_text(
                "# 复杂结构验证\n\n"
                "- [x] 已完成任务\n"
                "- [ ] 未完成任务\n"
                "  - 嵌套列表项\n\n"
                "| 字段名称 | 说明 |\n|---|---|\n" + rows + "\n",
                encoding="utf-8",
            )
            output = root / "out"
            subprocess.run(
                [sys.executable, str(EXPORTER), str(source), "--out-dir", str(output),
                 "--formats", "docx,pdf,html"],
                check=True, capture_output=True, text=True,
            )

            word = Document(output / "complex.docx")
            word_text = "\n".join(p.text for p in word.paragraphs)
            self.assertIn("[x] ", word_text)
            self.assertIn("[ ] ", word_text)
            self.assertIn("嵌套列表项", word_text)
            with zipfile.ZipFile(output / "complex.docx") as package:
                document_xml = package.read("word/document.xml").decode("utf-8")
                self.assertIn("<w:tblHeader", document_xml, "DOCX table header must repeat across pages")
                self.assertIn("<w:cantSplit", document_xml, "DOCX table rows must not split across pages")

            pdf = PdfReader(str(output / "complex.pdf"))
            self.assertGreater(len(pdf.pages), 1, "long table should flow onto multiple PDF pages")
            pdf_pages_text = [page.extract_text() or "" for page in pdf.pages]
            self.assertIn("[x]", "".join(pdf_pages_text))
            self.assertIn("[ ]", "".join(pdf_pages_text))
            self.assertIn("字段名称", pdf_pages_text[1], "PDF table header must repeat on continuation pages")

            soup = BeautifulSoup((output / "complex.html").read_text(encoding="utf-8"), "html.parser")
            checkboxes = soup.select('li input[type="checkbox"]')
            self.assertEqual(len(checkboxes), 2)
            self.assertTrue(checkboxes[0].has_attr("checked"))
            self.assertFalse(checkboxes[1].has_attr("checked"))
            self.assertIn("嵌套列表项", soup.get_text())

    def test_wide_tables_fit_page_width_in_docx_and_pdf(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            headers = [f"字段{i}" for i in range(1, 10)]
            header = "| " + " | ".join(headers) + " |"
            separator = "|" + "|".join(["---"] * len(headers)) + "|"
            values = [
                f"内容{i}-" + ("long-unbroken-value-" * 8) if i == 1 else f"第{i}列内容"
                for i in range(1, 10)
            ]
            body = "| " + " | ".join(values) + " |"
            source = root / "wide-table.md"
            source.write_text(
                "# 超宽表格验证\n\n" + header + "\n" + separator + "\n" + body + "\n",
                encoding="utf-8",
            )
            output = root / "out"
            subprocess.run(
                [sys.executable, str(EXPORTER), str(source), "--out-dir", str(output),
                 "--formats", "docx,pdf"],
                check=True, capture_output=True, text=True,
            )

            word = Document(output / "wide-table.docx")
            self.assertEqual(len(word.tables), 1)
            self.assertGreater(word.sections[0].page_width, word.sections[0].page_height)
            usable_width_cm = 29.7 - 3.17 - 3.17
            actual_width_cm = sum(column.width.cm for column in word.tables[0].columns)
            self.assertLessEqual(actual_width_cm, usable_width_cm + 0.2)
            self.assertIn("long-unbroken-value", word.tables[0].cell(1, 0).text)

            pdf = PdfReader(str(output / "wide-table.pdf"))
            self.assertTrue(pdf.pages)
            self.assertGreater(float(pdf.pages[0].mediabox.width), float(pdf.pages[0].mediabox.height))
            pdf_text = "\n".join(page.extract_text() or "" for page in pdf.pages)
            compact_pdf_text = "".join(pdf_text.split())
            for header_name in headers:
                self.assertIn(header_name, compact_pdf_text)
            # PDF extraction may insert line breaks inside narrow CJK cells;
            # normalize layout whitespace before asserting semantic preservation.
            self.assertIn("第9列内容", compact_pdf_text)

    def test_encoded_unicode_image_path_with_query_and_fragment(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            image_name = "架构 图.png"
            Image.new("RGB", (32, 16), "white").save(root / image_name)
            source = root / "encoded.md"
            source.write_text(
                "# 路径解析验证\n\n![架构示意图](架构%20图.png?width=320#preview)\n",
                encoding="utf-8",
            )
            output = root / "out"
            subprocess.run(
                [sys.executable, str(EXPORTER), str(source), "--out-dir", str(output),
                 "--formats", "docx,pdf,html"],
                check=True, capture_output=True, text=True,
            )
            with zipfile.ZipFile(output / "encoded.docx") as package:
                media = [name for name in package.namelist() if name.startswith("word/media/")]
                self.assertTrue(media, "percent-encoded local image path must resolve")
                document_xml = package.read("word/document.xml").decode("utf-8")
                self.assertIn('descr="架构示意图"', document_xml)
            pdf = PdfReader(str(output / "encoded.pdf"))
            self.assertTrue(
                [image for page in pdf.pages for image in page.images],
                "query and fragment must not prevent local image embedding",
            )
            soup = BeautifulSoup((output / "encoded.html").read_text(encoding="utf-8"), "html.parser")
            image = soup.find("img", alt="架构示意图")
            self.assertIsNotNone(image)
            self.assertEqual(
                image.get("src"),
                "%E6%9E%B6%E6%9E%84%20%E5%9B%BE.png?width=320#preview",
                "HTML should preserve the target while normalizing Unicode URL encoding",
            )

    def test_extreme_aspect_ratio_images_fit_docx_and_pdf_pages(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            Image.new("RGB", (2400, 300), "white").save(root / "banner.png")
            Image.new("RGB", (300, 2400), "white").save(root / "portrait.png")
            source = root / "images.md"
            source.write_text(
                "# 图片尺寸约束验证\n\n"
                "![超宽横幅](banner.png)\n\n"
                "![超高截图](portrait.png)\n\n"
                "![重复横幅](banner.png)\n",
                encoding="utf-8",
            )
            output = root / "out"
            export_result = subprocess.run(
                [sys.executable, str(EXPORTER), str(source), "--out-dir", str(output),
                 "--formats", "docx,pdf"],
                check=False, capture_output=True, text=True,
            )
            self.assertEqual(export_result.returncode, 0, export_result.stderr)

            word = Document(output / "images.docx")
            usable_width = word.sections[0].page_width - word.sections[0].left_margin - word.sections[0].right_margin
            usable_height = (word.sections[0].page_height - word.sections[0].top_margin
                             - word.sections[0].bottom_margin) * 0.65
            self.assertEqual(len(word.inline_shapes), 3)
            for shape in word.inline_shapes:
                self.assertLessEqual(shape.width, usable_width)
                self.assertLessEqual(shape.height, usable_height)
            with zipfile.ZipFile(output / "images.docx") as package:
                document_xml = package.read("word/document.xml").decode("utf-8")
                self.assertIn('descr="超宽横幅"', document_xml)
                self.assertIn('descr="超高截图"', document_xml)

            pdf = PdfReader(str(output / "images.pdf"))
            self.assertTrue(pdf.pages)
            # Count image draw operations, not unique image resources: PDF generators
            # may reuse one XObject when the same source image appears more than once.
            image_draws = []
            for page in pdf.pages:
                resources = page.get("/Resources", {})
                xobjects = resources.get("/XObject", {})
                contents = page.get_contents()
                if contents is None:
                    continue
                for operands, operator in ContentStream(contents, pdf).operations:
                    if operator == b"Do" and operands:
                        image_ref = xobjects.get(operands[0])
                        if image_ref is None:
                            continue
                        image_obj = image_ref.get_object()
                        if image_obj.get("/Subtype") == "/Image":
                            image_draws.append((int(image_obj.get("/Width", 0)), int(image_obj.get("/Height", 0))))
            self.assertEqual(len(image_draws), 3, f"expected 3 image placements, got {image_draws}")
            self.assertIn((2400, 300), image_draws, "wide banner must be embedded")
            self.assertIn((300, 2400), image_draws, "portrait screenshot must be embedded")
            pdf_text = "\n".join(page.extract_text() or "" for page in pdf.pages)
            self.assertIn("超宽横幅", pdf_text)
            self.assertIn("超高截图", pdf_text)
            self.assertIn("重复横幅", pdf_text)
            self.assertTrue(all(float(page.mediabox.width) > 0 and float(page.mediabox.height) > 0
                                for page in pdf.pages))

    def assert_all_formats(self, output, style):
        docx_path, pdf_path, html_path = (output / "sample-prd.docx", output / "sample-prd.pdf", output / "sample-prd.html")
        for path in (docx_path, pdf_path, html_path):
            self.assertTrue(path.is_file(), f"missing {path.name}")
            self.assertGreater(path.stat().st_size, 500, f"empty {path.name}")
        with zipfile.ZipFile(docx_path) as package:
            self.assertIn("word/document.xml", package.namelist())
            rels = package.read("word/_rels/document.xml.rels").decode("utf-8")
            self.assertIn("https://example.com/docs", rels)
            self.assertTrue(any(name.startswith("word/media/") for name in package.namelist()))
        word = Document(docx_path)
        word_text = "\n".join(p.text for p in word.paragraphs)
        word_text += "\n" + "\n".join(cell.text for table in word.tables for row in table.rows for cell in row.cells)
        self.assertIn(EXPECTED, word_text)
        self.assertIn("需求目标", word_text)
        with zipfile.ZipFile(docx_path) as package:
            document_xml = package.read("word/document.xml").decode("utf-8")
            self.assertIn('descr="本地示意图"', document_xml)
        self.assertIn("同一份主稿生成三种格式", word_text)
        self.assertEqual(word.styles["Normal"].font.size.pt, 16 if style == "government" else 12)
        self.assertAlmostEqual(word.sections[0].left_margin.cm, 2.8 if style == "government" else 3.17, places=1)
        pdf = PdfReader(str(pdf_path))
        pdf_text = "\n".join(page.extract_text() or "" for page in pdf.pages)
        self.assertIn(EXPECTED, pdf_text)
        self.assertIn("需求目标", pdf_text)
        self.assertIn("同一份主稿生成三种格式", pdf_text)
        self.assertTrue([image for page in pdf.pages for image in page.images], "local image binary must be embedded in PDF")
        self.assertIn("本地示意图", pdf_text)
        self.assertIn("asset.png", pdf_text)
        soup = BeautifulSoup(html_path.read_text(encoding="utf-8"), "html.parser")
        self.assertEqual(soup.html.get("lang"), "zh-CN")
        self.assertEqual(soup.body.get("data-style"), style)
        self.assertIsNotNone(soup.find("main"))
        self.assertIsNotNone(soup.find("h1"))
        self.assertIsNotNone(soup.find("table"))
        link = soup.find("a", href="https://example.com/docs")
        self.assertIsNotNone(link, "HTML must preserve original hyperlink target")
        image = soup.find("img", alt="本地示意图")
        self.assertIsNotNone(image)
        self.assertEqual(image.get("src"), "asset.png")
        self.assertIn(EXPECTED, soup.get_text())
        self.assertIsNotNone(soup.find("meta", attrs={"name": "viewport"}))

if __name__ == "__main__":
    unittest.main()
