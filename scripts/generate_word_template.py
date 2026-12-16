#!/usr/bin/env python3
"""Generate the built-in PRD Word template with a government-document-inspired layout."""
from argparse import ArgumentParser
from pathlib import Path

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


def font(run, east="仿宋_GB2312", size=16, bold=False, color=None):
    run.font.name = "Times New Roman"
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), east)
    run.font.size = Pt(size)
    run.bold = bold
    if color:
        run.font.color.rgb = RGBColor(*color)


def paragraph(doc, text, style=None, indent=True):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.first_line_indent = Cm(0.74) if indent else Cm(0)
    p.paragraph_format.line_spacing = Pt(28)
    r = p.add_run(text)
    font(r)
    return p


def heading(doc, text, level=1):
    names = {
        1: "PRD 一级标题",
        2: "PRD 二级标题",
        3: "PRD 三级标题",
        4: "PRD 四级标题",
    }
    fonts = {1: "黑体", 2: "楷体_GB2312", 3: "仿宋_GB2312", 4: "仿宋_GB2312"}
    p = doc.add_paragraph(style=names[level])
    p.paragraph_format.first_line_indent = Cm(0)
    r = p.add_run(text)
    font(r, fonts[level], 16, False)
    return p


def build(path: Path):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.top_margin, sec.bottom_margin = Cm(3.7), Cm(3.5)
    sec.left_margin, sec.right_margin = Cm(2.8), Cm(2.6)
    sec.header_distance, sec.footer_distance = Cm(1.5), Cm(1.75)

    # A 28 pt baseline grid approximates the standard 22-line / 28-character page layout.
    sect_pr = sec._sectPr
    existing_grid = sect_pr.find(qn("w:docGrid"))
    if existing_grid is not None:
        sect_pr.remove(existing_grid)
    grid = OxmlElement("w:docGrid")
    grid.set(qn("w:type"), "linesAndChars")
    grid.set(qn("w:linePitch"), "560")
    grid.set(qn("w:charSpace"), "0")
    sect_pr.append(grid)
    doc.settings.odd_and_even_pages_header_footer = True

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "仿宋_GB2312")
    normal.font.size = Pt(16)
    normal.paragraph_format.line_spacing = Pt(28)
    normal.paragraph_format.space_after = Pt(0)

    from docx.enum.style import WD_STYLE_TYPE
    for name, east, bold in (
        ("PRD 一级标题", "黑体", False),
        ("PRD 二级标题", "楷体_GB2312", False),
        ("PRD 三级标题", "仿宋_GB2312", False),
        ("PRD 四级标题", "仿宋_GB2312", False),
    ):
        st = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        st.base_style = normal
        st.font.name = "Times New Roman"
        st._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), east)
        st.font.size = Pt(16)
        st.font.bold = bold
        st.paragraph_format.first_line_indent = Cm(0)
        st.paragraph_format.space_before = Pt(12 if name == "PRD 一级标题" else 6)
        st.paragraph_format.space_after = Pt(0)
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.line_spacing = Pt(28)

    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    hp.paragraph_format.first_line_indent = Cm(0)
    font(hp.add_run("产品需求文档（PRD）"), "仿宋_GB2312", 10, color=(128, 128, 128))
    def add_page_number(footer, alignment):
        p = footer.paragraphs[0]
        p.alignment = alignment
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        font(p.add_run("— "), "宋体", 14)
        field = OxmlElement("w:fldSimple")
        field.set(qn("w:instr"), " PAGE ")
        field_run = OxmlElement("w:r")
        rpr = OxmlElement("w:rPr")
        rfonts = OxmlElement("w:rFonts")
        rfonts.set(qn("w:eastAsia"), "宋体")
        rpr.append(rfonts)
        size = OxmlElement("w:sz")
        size.set(qn("w:val"), "28")
        rpr.append(size)
        field_run.append(rpr)
        page_text = OxmlElement("w:t")
        page_text.text = "1"
        field_run.append(page_text)
        field.append(field_run)
        p._p.append(field)
        font(p.add_run(" —"), "宋体", 14)

    add_page_number(sec.footer, WD_ALIGN_PARAGRAPH.RIGHT)
    add_page_number(sec.even_page_footer, WD_ALIGN_PARAGRAPH.LEFT)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.first_line_indent = Cm(0)
    title.paragraph_format.space_after = Pt(18)
    font(title.add_run("产品需求文档"), "方正小标宋简体", 22)

    meta = doc.add_table(rows=3, cols=4)
    meta.style = "Table Grid"
    meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta.autofit = False
    widths = [Cm(2.2), Cm(5.4), Cm(2.2), Cm(5.4)]
    rows = [
        ("需求名称", "【填写需求名称】", "需求编号", "【填写编号】"),
        ("产品/项目", "【填写产品或项目】", "需求版本", "【填写版本】"),
        ("需求负责人", "【填写负责人】", "文档状态", "【草稿/评审中/已确认】"),
    ]
    for row, values in zip(meta.rows, rows):
        for idx, value in enumerate(values):
            cell = row.cells[idx]
            cell.width = widths[idx]
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            cell.text = value
            for p in cell.paragraphs:
                p.paragraph_format.first_line_indent = Cm(0)
                p.paragraph_format.line_spacing = 1.15
                for run in p.runs:
                    font(run, "黑体" if idx in (0, 2) else "仿宋_GB2312", 10, idx in (0, 2))

    heading(doc, "一、需求背景")
    paragraph(doc, "说明需求来源、业务现状、当前问题及提出原因。只记录有来源依据的事实。")
    heading(doc, "二、需求目标")
    paragraph(doc, "说明本次要解决的问题和期望结果；没有依据的量化指标不得臆造。")
    heading(doc, "三、功能清单")
    paragraph(doc, "概览本次需求范围，功能项应与后续功能详细描述逐项对应。")
    note = paragraph(doc, "注：功能清单用于概览本次需求范围，具体需求内容及验收规则以对应功能的详细描述为准。", indent=False)
    for run in note.runs:
        font(run, "楷体_GB2312", 12)
    heading(doc, "四、功能详细描述")
    heading(doc, "4.1 【功能名称】", 2)
    heading(doc, "4.1.1 【业务规则或子场景】", 3)
    heading(doc, "（1）【具体规则】", 4)
    for text in (
        "功能说明：描述触发条件、适用角色、操作行为、业务规则、处理结果及边界。",
        "前置条件/权限：",
        "操作与系统反馈：",
        "业务规则/异常处理：",
        "验收标准：前置条件……；执行操作……；预期结果……。",
    ):
        paragraph(doc, text)
    for title, content in (
        ("五、范围与约束", "范围内：\n范围外："),
        ("六、流程与状态（按需保留）", "明确流程起点、角色/权限、操作、状态变化、分支、失败/恢复及结束条件。"),
        ("七、数据与字段规则（按需保留）", "按需说明字段含义、类型、必填、长度/精度、取值、默认值、校验和数据变化。"),
        ("八、依赖与风险（按需保留）", "记录已确认依赖、风险、影响及处理方式；未知项明确标记。"),
        ("九、验收标准", "每项验收均应包含明确前置条件/数据、操作和可观察、可判定的预期结果。"),
        ("十、待确认事项（按需保留）", "列出 UNKNOWN / CONFLICT / PROPOSED 项、影响及责任方；已解决项移除或转为确认结论。"),
        ("附：修订记录（按需保留）", "版本、日期、修订人、修订说明"),
    ):
        heading(doc, title)
        paragraph(doc, content)

    doc.core_properties.title = "产品需求文档（公文版式风格模板）"
    doc.core_properties.subject = "PRD Word 模板；参考 GB/T 9704—2012 版式风格，非正式公文模板"
    doc.core_properties.author = "PRD Design Assistant"
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="dist/PRD-党政公文风格模板.docx")
    args = parser.parse_args()
    target = Path(args.output)
    build(target)
    print(f"Generated Word template: {target}")


if __name__ == "__main__":
    main()
