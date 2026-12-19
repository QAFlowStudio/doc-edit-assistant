#!/usr/bin/env python3
"""Export one Markdown document to styled DOCX, searchable PDF, and semantic HTML."""
from __future__ import annotations
import argparse
import textwrap
import html
from pathlib import Path
from urllib.parse import unquote, urlsplit
import mistune
from bs4 import BeautifulSoup, NavigableString, Tag
from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Emu, Pt
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import cm as rl_cm
from reportlab.lib.utils import ImageReader
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import Flowable, HRFlowable, ListFlowable, ListItem, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle, Preformatted, Image as RLImage, KeepTogether
from xml.sax.saxutils import escape

STYLES = {
    "internet": {
        "name": "国内互联网企业通用文档风格", "body_font": "宋体", "body_size": 12, "line": 1.5,
        "margins": (2.54, 2.54, 3.17, 3.17),
        "heading": {1: ("黑体", 16, True, "center"), 2: ("黑体", 14, True, "left"), 3: ("楷体_GB2312", 12, True, "left"), 4: ("宋体", 12, True, "left")},
    },
    "government": {
        "name": "公文版式风格（PRD 适配）", "body_font": "仿宋_GB2312", "body_size": 16, "line": 28,
        "margins": (3.7, 3.5, 2.8, 2.6),
        "heading": {1: ("黑体", 16, False, "left"), 2: ("楷体_GB2312", 16, False, "left"), 3: ("仿宋_GB2312", 16, False, "left"), 4: ("仿宋_GB2312", 16, False, "left")},
    },
}

def render_markdown(source: str) -> str:
    renderer = mistune.create_markdown(plugins=["table", "task_lists", "strikethrough", "url"])
    return renderer(source)


def extract_document_title(source_html: str, fallback: str) -> str:
    """Use the document's first-level heading as metadata title when available."""
    soup = BeautifulSoup(source_html, "html.parser")
    heading = soup.find("h1")
    title = heading.get_text(" ", strip=True) if heading else ""
    return title or fallback

def set_run_font(run, east: str, size: float, bold: bool = False, italic: bool = False):
    run.font.name = "Times New Roman"
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), east)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic

def add_hyperlink(paragraph, text: str, url: str, east: str, size: float, bold=False, italic=False):
    relationship_id = paragraph.part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), relationship_id)
    run = OxmlElement("w:r")
    properties = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0563C1")
    properties.append(color)
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    properties.append(underline)
    fonts = OxmlElement("w:rFonts")
    fonts.set(qn("w:eastAsia"), east)
    properties.append(fonts)
    size_node = OxmlElement("w:sz")
    size_node.set(qn("w:val"), str(int(size * 2)))
    properties.append(size_node)
    if bold:
        properties.append(OxmlElement("w:b"))
    if italic:
        properties.append(OxmlElement("w:i"))
    run.append(properties)
    text_node = OxmlElement("w:t")
    text_node.text = text
    run.append(text_node)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def resolve_local_asset(src: str, base_dir: Path | None = None) -> Path | None:
    """Resolve only local assets contained by the source directory; fail closed on bad paths."""
    if not base_dir or not isinstance(src, str) or not src:
        return None
    try:
        parsed = urlsplit(src)
        if parsed.scheme or not parsed.path:
            return None
        base_path = Path(base_dir).resolve()
        candidate = (base_path / unquote(parsed.path)).resolve()
        candidate.relative_to(base_path)
        return candidate if candidate.is_file() else None
    except (OSError, RuntimeError, ValueError):
        # Malformed URLs, symlink loops, inaccessible paths, and traversal all
        # degrade to the source-reference fallback instead of aborting export.
        return None


def add_inline_runs(paragraph, node, style, size=None, base_dir=None, max_image_width=None, max_image_height=None):
    size = size or style["body_size"]
    east = style["body_font"]
    def walk(item, bold=False, italic=False, code=False):
        if isinstance(item, NavigableString):
            if str(item):
                run = paragraph.add_run(str(item))
                run_font = "等宽字体" if code and not any("\u4e00" <= char <= "\u9fff" for char in str(item)) else east
                set_run_font(run, run_font, size, bold, italic)
            return
        if not isinstance(item, Tag):
            return
        bold = bold or item.name in ("strong", "b")
        italic = italic or item.name in ("em", "i")
        code = code or item.name == "code"
        if item.name == "br":
            paragraph.add_run().add_break()
            return
        if item.name == "input" and item.get("type") == "checkbox":
            marker = "[x] " if item.has_attr("checked") else "[ ] "
            run = paragraph.add_run(marker)
            set_run_font(run, east, size, bold, italic)
            return
        if item.name == "img":
            alt, src = item.get("alt", "图片"), item.get("src", "")
            local_path = resolve_local_asset(src, base_dir)
            embedded = False
            if local_path:
                try:
                    pixel_width, pixel_height = ImageReader(str(local_path)).getSize()
                    max_width = max_image_width or Cm(12)
                    max_height = max_image_height or Cm(18)
                    scale = min(
                        max_width / Emu(pixel_width * 9525),
                        max_height / Emu(pixel_height * 9525),
                        1.0,
                    )
                    picture = paragraph.add_run().add_picture(
                        str(local_path),
                        width=Emu(int(pixel_width * scale * 9525)),
                        height=Emu(int(pixel_height * scale * 9525)),
                    )
                    picture._inline.docPr.set("descr", alt)
                    embedded = True
                except Exception:
                    # A broken or unsupported image must not abort the whole export.
                    embedded = False
            if not embedded:
                run = paragraph.add_run(f"[图片：{alt}]" + (f"（{src}）" if src else ""))
                set_run_font(run, east, size, bold, italic)
            return
        if item.name == "a":
            href = item.get("href", "")
            label = item.get_text()
            if href:
                add_hyperlink(paragraph, label or href, href, east, size, bold, italic)
            else:
                for child in item.children:
                    walk(child, bold, italic, code)
            return
        for child in item.children:
            walk(child, bold, italic, code)
    walk(node)

def set_cell_shading(cell, fill="EAF0F6"):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    cell._tc.get_or_add_tcPr().append(shd)

def export_docx(source_html: str, output: Path, style_name: str, base_dir: Path | None = None, title: str | None = None):
    style = STYLES[style_name]
    soup = BeautifulSoup(source_html, "html.parser")
    wide_table = any(
        max((len(row.find_all(["th", "td"], recursive=False)) for row in table.find_all("tr")), default=0) > 6
        for table in soup.find_all("table")
    )
    doc = Document()
    sec = doc.sections[0]
    top, bottom, left, right = style["margins"]
    # Switch the document to landscape when a table cannot remain readable
    # within a portrait page's available width.
    sec.page_width, sec.page_height = (
        (Cm(29.7), Cm(21)) if wide_table else (Cm(21), Cm(29.7))
    )
    sec.top_margin, sec.bottom_margin = Cm(top), Cm(bottom)
    sec.left_margin, sec.right_margin = Cm(left), Cm(right)
    sec.header_distance, sec.footer_distance = Cm(1.5), Cm(1.75)
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), style["body_font"])
    normal.font.size = Pt(style["body_size"])
    normal.paragraph_format.line_spacing = Pt(style["line"]) if style_name == "government" else style["line"]
    normal.paragraph_format.first_line_indent = Pt(32 if style_name == "government" else 24)
    normal.paragraph_format.space_after = Pt(0 if style_name == "government" else 6)
    heading_styles = {}
    for level, (font, size, bold, alignment) in style["heading"].items():
        name = f"PRD Export Heading {level}"
        heading_styles[level] = name
        st = doc.styles.add_style(name, 1)
        st.base_style = normal
        st.font.name = "Times New Roman"
        st._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), font)
        st.font.size, st.font.bold = Pt(size), bold
        st.paragraph_format.first_line_indent = Pt(0)
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.space_before = Pt(12 if level == 1 else 8)
        st.paragraph_format.space_after = Pt(6)
        st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER if alignment == "center" else WD_ALIGN_PARAGRAPH.LEFT

    def add_block(node, depth=0):
        name = getattr(node, "name", None)
        if name in ("h1", "h2", "h3", "h4"):
            p = doc.add_paragraph(style=heading_styles[int(name[1])])
            add_inline_runs(p, node, style, style["heading"][int(name[1])][1], base_dir, sec.page_width - sec.left_margin - sec.right_margin, (sec.page_height - sec.top_margin - sec.bottom_margin) * 0.65)
        elif name == "p":
            add_inline_runs(doc.add_paragraph(), node, style, base_dir=base_dir, max_image_width=sec.page_width - sec.left_margin - sec.right_margin, max_image_height=(sec.page_height - sec.top_margin - sec.bottom_margin) * 0.65)
        elif name in ("ul", "ol"):
            for li in node.find_all("li", recursive=False):
                p = doc.add_paragraph(style="List Bullet" if name == "ul" else "List Number")
                p.paragraph_format.left_indent = Cm(0.75 + depth * 0.4)
                p.paragraph_format.first_line_indent = Pt(0)
                for child in li.children:
                    if isinstance(child, Tag) and child.name in ("ul", "ol"):
                        continue
                    add_inline_runs(p, child, style, base_dir=base_dir, max_image_width=sec.page_width - sec.left_margin - sec.right_margin, max_image_height=(sec.page_height - sec.top_margin - sec.bottom_margin) * 0.65)
                for nested in li.find_all(["ul", "ol"], recursive=False):
                    add_block(nested, depth + 1)
        elif name == "blockquote":
            for child in node.find_all(["p", "ul", "ol"], recursive=False):
                add_block(child, depth)
        elif name == "pre":
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.5)
            code_text = node.get_text()
            code_font = "等宽字体" if not any("\u4e00" <= char <= "\u9fff" for char in code_text) else style["body_font"]
            set_run_font(p.add_run(code_text), code_font, 9)
        elif name == "table":
            rows = node.find_all("tr")
            if not rows:
                return
            width = max(len(row.find_all(["th", "td"], recursive=False)) for row in rows)
            table = doc.add_table(rows=len(rows), cols=width)
            table.style = "Table Grid"
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            # Constrain wide tables to the usable page width instead of relying on
            # Word's content-driven autofit, which can push columns into the margins.
            table.autofit = False
            column_width = Cm((sec.page_width.cm - left - right) / width)
            for column in table.columns:
                column.width = column_width
            for ri, row in enumerate(table.rows):
                tr_pr = row._tr.get_or_add_trPr()
                if ri == 0 and rows[0].find("th", recursive=False):
                    header = OxmlElement("w:tblHeader")
                    header.set(qn("w:val"), "true")
                    tr_pr.append(header)
                # Keep each table row intact; long tables may continue on later pages.
                tr_pr.append(OxmlElement("w:cantSplit"))
            for ri, row in enumerate(rows):
                for ci, source_cell in enumerate(row.find_all(["th", "td"], recursive=False)):
                    cell = table.cell(ri, ci)
                    cell.width = column_width
                    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                    cell.text = ""
                    p = cell.paragraphs[0]
                    p.paragraph_format.first_line_indent = Pt(0)
                    # Images inside a table cell must fit the cell, not the full page frame.
                    add_inline_runs(
                        p,
                        source_cell,
                        style,
                        min(style["body_size"], 10),
                        base_dir,
                        max(Cm(1), column_width - Cm(0.25)),
                        (sec.page_height - sec.top_margin - sec.bottom_margin) * 0.4,
                    )
                    if ri == 0 or source_cell.name == "th":
                        set_cell_shading(cell)
                        for run in p.runs:
                            run.bold = True
        elif name == "hr":
            doc.add_paragraph("—" * 24)
        elif name == "div":
            for child in node.find_all(recursive=False):
                add_block(child, depth)

    for child in soup.body.children if soup.body else soup.children:
        if isinstance(child, Tag):
            add_block(child)
    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.paragraph_format.first_line_indent = Pt(0)
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), " PAGE ")
    footer._p.append(field)
    doc.core_properties.title = title or output.stem
    doc.core_properties.subject = style["name"]
    doc.core_properties.author = "Doc Edit Assistant"
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)

def reportlab_styles(style_name: str):
    style = STYLES[style_name]
    pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))
    base = getSampleStyleSheet()
    body = ParagraphStyle("PRDBody", parent=base["BodyText"], fontName="STSong-Light",
        fontSize=10.5 if style_name == "internet" else 12, leading=16 if style_name == "internet" else 28,
        firstLineIndent=24 if style_name == "internet" else 32, spaceAfter=7, wordWrap="CJK")
    headings = {}
    for level, (_, size, bold, alignment) in style["heading"].items():
        headings[level] = ParagraphStyle(f"PRDH{level}", parent=base["Heading1"], fontName="STSong-Light",
            fontSize=size * 0.75, leading=size * 0.95, spaceBefore=12 if level == 1 else 8,
            spaceAfter=6, alignment=TA_CENTER if alignment == "center" else TA_LEFT, wordWrap="LTR")
    return body, headings

def pdf_inline(node, base_dir: Path | None = None, max_image_width: float = 400, max_image_height: float = 300) -> str:
    if isinstance(node, NavigableString):
        return escape(str(node)).replace("\n", "<br/>")
    if not isinstance(node, Tag):
        return ""
    content = "".join(pdf_inline(c, base_dir, max_image_width, max_image_height) for c in node.children)
    if node.name in ("strong", "b"):
        return f"<b>{content}</b>"
    if node.name in ("em", "i"):
        return f"<i>{content}</i>"
    if node.name == "code":
        return f"<font name='STSong-Light'>{content}</font>"
    if node.name == "br":
        return "<br/>"
    if node.name == "input" and node.get("type") == "checkbox":
        return "[x] " if node.has_attr("checked") else "[ ] "
    if node.name == "img":
        raw_alt, raw_src = node.get("alt", "图片"), node.get("src", "")
        alt, src = escape(raw_alt), escape(raw_src)
        local_path = resolve_local_asset(raw_src, base_dir)
        if local_path:
            try:
                width, height = ImageReader(str(local_path)).getSize()
                scale = min(max_image_width / max(width, 1), max_image_height / max(height, 1), 1.0)
                image_tag = (
                    f'<img src="{html.escape(str(local_path), quote=True)}" '
                    f'width="{width * scale:.1f}" height="{height * scale:.1f}" valign="middle"/>'
                )
                return image_tag + f" [图片：{alt}]" + (f"（{src}）" if src else "")
            except Exception:
                pass
        return f"[图片：{alt}]" + (f"（{src}）" if src else "")
    if node.name == "a":
        href = escape(node.get("href", ""), {'"': "&quot;"})
        return f'<link href="{href}">{content}</link>'
    return content

class ImageCaptionFlowable(Flowable):
    """Draw image captions without routing them through Paragraph's CJK line splitter."""
    def __init__(self, text: str, font_name: str = "STSong-Light", font_size: float = 8, leading: float = 10):
        super().__init__()
        self.lines = textwrap.fill(text, width=48, break_long_words=True).splitlines() or [""]
        self.font_name = font_name
        self.font_size = font_size
        self.leading = leading

    def wrap(self, avail_width, avail_height):
        self.width = avail_width
        self.height = max(self.leading, len(self.lines) * self.leading)
        return self.width, self.height

    def draw(self):
        self.canv.saveState()
        self.canv.setFont(self.font_name, self.font_size)
        for index, line in enumerate(self.lines):
            self.canv.drawString(0, self.height - self.font_size - index * self.leading, line)
        self.canv.restoreState()



class LocalPDFImage(RLImage):
    """Draw local files by path so ReportLab keys XObjects by filename, not pixels alone.

    ReportLab's ImageReader cache digest omits image dimensions. Two different
    images with identical raw pixel bytes (for example, solid-color images with
    equal pixel counts but different aspect ratios) can therefore collide and
    reuse the first image's dimensions and content. Passing the verified local
    filename to Canvas.drawImage gives each distinct source path its own stable
    XObject while still reusing repeated references to the same file.
    """
    def draw(self):
        dx = getattr(self, "_offs_x", 0)
        dy = getattr(self, "_offs_y", 0)
        self.canv.drawImage(
            self.filename,
            dx,
            dy,
            self.drawWidth,
            self.drawHeight,
            mask=self._mask,
        )


def export_pdf(source_html: str, output: Path, style_name: str, base_dir: Path | None = None, title: str | None = None):
    style = STYLES[style_name]
    body_style, heading_styles = reportlab_styles(style_name)
    soup = BeautifulSoup(source_html, "html.parser")
    wide_table = any(
        max((len(row.find_all(["th", "td"], recursive=False)) for row in table.find_all("tr")), default=0) > 6
        for table in soup.find_all("table")
    )
    page_size = landscape(A4) if wide_table else A4
    top, bottom, left, right = style["margins"]
    doc = SimpleDocTemplate(str(output), pagesize=page_size, topMargin=top * rl_cm, bottomMargin=bottom * rl_cm,
        leftMargin=left * rl_cm, rightMargin=right * rl_cm, title=title or output.stem, author="Doc Edit Assistant")
    story = []
    def add_block(node):
        name = getattr(node, "name", None)
        if name in ("h1", "h2", "h3", "h4"):
            story.append(Paragraph(pdf_inline(node, base_dir, max(1, doc.width - max(body_style.firstLineIndent, 100)), doc.height * 0.65), heading_styles[int(name[1])]))
        elif name == "p":
            if node.find("img"):
                def append_image_parts(item):
                    if isinstance(item, Tag) and item.name == "img":
                        raw_src = item.get("src", "")
                        raw_alt = item.get("alt", "图片")
                        local_path = resolve_local_asset(raw_src, base_dir)
                        if local_path:
                            try:
                                image_width, image_height = ImageReader(str(local_path)).getSize()
                                scale = min(
                                    max(1, doc.width - 24) / max(image_width, 1),
                                    (doc.height * 0.65) / max(image_height, 1),
                                    1.0,
                                )
                                caption = f"[图片：{escape(raw_alt)}]" + (f"（{escape(raw_src)}）" if raw_src else "")
                                # Keep the image and its identifying caption together
                                # when the remaining page space is insufficient.
                                story.append(KeepTogether([
                                    LocalPDFImage(
                                        str(local_path),
                                        width=image_width * scale,
                                        height=image_height * scale,
                                    ),
                                    ImageCaptionFlowable(caption),
                                ]))
                                return
                            except Exception:
                                pass
                        fallback = f"[图片：{escape(raw_alt)}]" + (f"（{escape(raw_src)}）" if raw_src else "")
                        story.append(ImageCaptionFlowable(fallback))
                        return
                    if isinstance(item, Tag) and item.find("img"):
                        for child in item.children:
                            append_image_parts(child)
                        return
                    # Markdown image paragraphs commonly contain indentation/newline
                    # text nodes around the image. A lone <br/> becomes an empty
                    # CJK fragment in ReportLab and can crash its splitter.
                    if isinstance(item, NavigableString) and not str(item).strip():
                        return
                    fragment = pdf_inline(item, base_dir, doc.width, doc.height * 0.65)
                    if fragment.strip() and fragment.strip() != "<br/>":
                        story.append(Paragraph(
                            fragment,
                            ParagraphStyle("PRDImageAdjacentText", parent=body_style, wordWrap="LTR"),
                        ))
                for child in node.children:
                    append_image_parts(child)
            else:
                story.append(Paragraph(pdf_inline(node, base_dir, doc.width, doc.height * 0.65), body_style))
        elif name in ("ul", "ol"):
            def build_list(list_node, depth=0):
                items = []
                for li in list_node.find_all("li", recursive=False):
                    content = " ".join(pdf_inline(c, base_dir, doc.width, doc.height * 0.65) for c in li.contents if not (isinstance(c, Tag) and c.name in ("ul", "ol")))
                    children = [build_list(child, depth + 1) for child in li.find_all(["ul", "ol"], recursive=False)]
                    items.append(ListItem([Paragraph(content, body_style), *children], leftIndent=14))
                return ListFlowable(items, bulletType="bullet" if list_node.name == "ul" else "1", leftIndent=20 + depth * 12)
            story.extend([build_list(node), Spacer(1, 6)])
        elif name == "blockquote":
            for child in node.find_all(["p", "ul", "ol"], recursive=False):
                add_block(child)
        elif name == "pre":
            story.append(Preformatted(node.get_text(), ParagraphStyle("Code", fontName="STSong-Light", fontSize=8, leading=11)))
        elif name == "table":
            data = []
            for row in node.find_all("tr"):
                source_cells = row.find_all(["th", "td"], recursive=False)
                data.append([
                    Paragraph(
                        pdf_inline(
                            cell,
                            base_dir,
                            max(1, doc.width / max(len(source_cells), 1) - 10),
                            doc.height * 0.4,
                        ),
                        ParagraphStyle(
                            "Cell",
                            parent=body_style,
                            fontSize=8.5,
                            leading=12,
                            firstLineIndent=0,
                            # ReportLab's CJK splitter can fail on the empty text
                            # fragment generated by an inline image tag.
                            wordWrap="LTR" if cell.find("img") else "CJK",
                        ),
                    )
                    for cell in source_cells
                ])
            if data:
                column_count = max(len(row) for row in data)
                # Fixed page-aware widths prevent content-heavy or many-column
                # tables from exceeding the PDF frame; Paragraph cells wrap inside.
                column_width = doc.width / column_count
                table = Table(
                    data,
                    colWidths=[column_width] * column_count,
                    repeatRows=1,
                    hAlign="LEFT",
                    splitByRow=1,
                )
                table.setStyle(TableStyle([
                    ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#9AA6B2")),
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#EAF0F6")),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                    ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ]))
                story.extend([table, Spacer(1, 8)])
        elif name == "hr":
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.grey, spaceBefore=6, spaceAfter=6))
        elif name == "div":
            for child in node.find_all(recursive=False):
                add_block(child)
    for child in soup.body.children if soup.body else soup.children:
        if isinstance(child, Tag):
            add_block(child)
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.build(story)

def export_html(source_html: str, output: Path, title: str, style_name: str):
    if style_name == "government":
        css = """
:root{color-scheme:light;font-family:serif;color:#202a35;background:#fff}
body{max-width:900px;margin:0 auto;padding:2rem 1.25rem;line-height:1.8;font-family:"FangSong","仿宋_GB2312",serif}
h1,h2,h3,h4{line-height:1.5;margin:1.25em 0 .55em;font-weight:normal}h1{font-size:1.25rem}h2{font-size:1.2rem}h3,h4{font-size:1.1rem}
p{margin:.6em 0;text-indent:2em}table{border-collapse:collapse;width:100%;display:block;overflow-x:auto;margin:1em 0}th,td{border:1px solid #cbd3dc;padding:.45rem .6rem;text-align:left;vertical-align:top;text-indent:0}th{background:#f1f1f1}blockquote{margin:1em 0;padding:.2em 1em;border-left:3px solid #9aa6b2;color:#52606d}pre{overflow-x:auto;padding:.8em;background:#f4f6f8;border-radius:4px}code{font-family:ui-monospace,monospace}a{color:#155eef;overflow-wrap:anywhere}li{margin:.25em 0}img{max-width:100%;height:auto}
"""
    else:
        css = """
:root{color-scheme:light;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;color:#202a35;background:#fff}
body{max-width:960px;margin:0 auto;padding:2rem 1.25rem;line-height:1.65}
h1,h2,h3,h4{line-height:1.35;margin:1.5em 0 .6em}h1{font-size:1.65rem;text-align:center}h2{font-size:1.35rem}h3{font-size:1.15rem}
p{margin:.65em 0}table{border-collapse:collapse;width:100%;display:block;overflow-x:auto;margin:1em 0}th,td{border:1px solid #cbd3dc;padding:.5rem .65rem;text-align:left;vertical-align:top}th{background:#eef2f6}blockquote{margin:1em 0;padding:.2em 1em;border-left:3px solid #9aa6b2;color:#52606d}pre{overflow-x:auto;padding:.8em;background:#f4f6f8;border-radius:4px}code{font-family:ui-monospace,monospace}a{color:#155eef;overflow-wrap:anywhere}li{margin:.25em 0}img{max-width:100%;height:auto}
"""
    document = ("<!doctype html>\n<html lang=\"zh-CN\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        "<meta name=\"generator\" content=\"Doc Edit Assistant\">\n<title>" + html.escape(title)
        + "</title>\n<style>" + css + "</style>\n</head>\n<body data-style=\"" + style_name
        + "\">\n<main>\n" + source_html + "\n</main>\n</body>\n</html>\n")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(document, encoding="utf-8")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Markdown document source")
    parser.add_argument("--out-dir", type=Path, default=Path("dist"))
    parser.add_argument("--formats", default="docx,pdf,html", help="Comma-separated: docx,pdf,html")
    parser.add_argument("--style", choices=STYLES, default="internet")
    parser.add_argument("--name", help="Output basename; defaults to source stem")
    args = parser.parse_args()
    if not args.source.is_file():
        parser.error(f"source file not found: {args.source}")
    formats = [item.strip().lower() for item in args.formats.split(",") if item.strip()]
    unsupported = set(formats) - {"docx", "pdf", "html"}
    if unsupported or not formats:
        parser.error(f"unsupported or empty formats: {sorted(unsupported)}")
    rendered = render_markdown(args.source.read_text(encoding="utf-8"))
    basename = args.name or args.source.stem
    document_title = extract_document_title(rendered, basename)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    if "docx" in formats:
        export_docx(rendered, args.out_dir / f"{basename}.docx", args.style, args.source.resolve().parent, document_title)
    if "pdf" in formats:
        export_pdf(rendered, args.out_dir / f"{basename}.pdf", args.style, args.source.resolve().parent, document_title)
    if "html" in formats:
        export_html(rendered, args.out_dir / f"{basename}.html", document_title, args.style)
    print("Exported: " + ", ".join(str(args.out_dir / f"{basename}.{ext}") for ext in formats))

if __name__ == "__main__":
    main()
