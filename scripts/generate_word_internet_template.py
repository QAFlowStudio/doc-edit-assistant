#!/usr/bin/env python3
"""Generate an editable PRD Word template using the internet-general style preset."""
from argparse import ArgumentParser
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


def set_run_font(run, east="宋体", size=12, bold=False):
    run.font.name = "Times New Roman"
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), east)
    run.font.size = Pt(size)
    run.bold = bold


def add_heading(doc, text, level=1):
    p = doc.add_paragraph(style=f"Internet Heading {level}")
    p.add_run(text)
    return p


def add_body(doc, text, indent=True):
    p = doc.add_paragraph(style="Normal")
    if not indent:
        p.paragraph_format.first_line_indent = Pt(0)
    p.add_run(text)
    return p


def build(path: Path):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.top_margin = sec.bottom_margin = Cm(2.54)
    sec.left_margin = sec.right_margin = Cm(3.17)
    sec.header_distance = Cm(1.5)
    sec.footer_distance = Cm(1.75)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), "宋体")
    normal.font.size = Pt(12)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.first_line_indent = Pt(24)
    normal.paragraph_format.space_before = Pt(6)
    normal.paragraph_format.space_after = Pt(6)

    from docx.enum.style import WD_STYLE_TYPE
    heading_specs = {
        1: ("黑体", 16, True, WD_ALIGN_PARAGRAPH.CENTER),
        2: ("黑体", 14, True, WD_ALIGN_PARAGRAPH.LEFT),
        3: ("楷体_GB2312", 12, True, WD_ALIGN_PARAGRAPH.LEFT),
        4: ("宋体", 12, True, WD_ALIGN_PARAGRAPH.LEFT),
    }
    for level, (east, size, bold, alignment) in heading_specs.items():
        name = f"Internet Heading {level}"
        st = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        st.base_style = normal
        st.font.name = "Times New Roman"
        st._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), east)
        st.font.size = Pt(size)
        st.font.bold = bold
        st.paragraph_format.first_line_indent = Pt(0)
        st.paragraph_format.alignment = alignment
        st.paragraph_format.space_before = Pt(12 if level == 1 else 8)
        st.paragraph_format.space_after = Pt(6)
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.line_spacing = 1.5

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.first_line_indent = Pt(0)
    title.paragraph_format.space_after = Pt(18)
    set_run_font(title.add_run("产品需求文档"), "黑体", 18, True)

    meta = doc.add_table(rows=3, cols=4)
    meta.style = "Table Grid"
    meta_rows = [
        ("需求名称", "【填写需求名称】", "需求编号", "【填写编号】"),
        ("产品/项目", "【填写产品或项目】", "需求版本", "【填写版本】"),
        ("负责人", "【填写负责人】", "文档状态", "【草稿/评审中/已确认】"),
    ]
    for row, values in zip(meta.rows, meta_rows):
        for cell, value in zip(row.cells, values):
            cell.text = value
            for p in cell.paragraphs:
                p.paragraph_format.first_line_indent = Pt(0)
                p.paragraph_format.line_spacing = 1.15
                for run in p.runs:
                    set_run_font(run, "黑体" if value in ("需求名称", "需求编号", "产品/项目", "需求版本", "负责人", "文档状态") else "宋体", 10, value in ("需求名称", "需求编号", "产品/项目", "需求版本", "负责人", "文档状态"))

    add_heading(doc, "1 需求背景", 1)
    add_body(doc, "说明需求来源、业务现状、当前问题及提出原因。只记录有来源依据的事实。")
    add_heading(doc, "2 需求目标", 1)
    add_body(doc, "说明本次要解决的问题和期望结果；没有依据的量化指标不得臆造。")
    add_heading(doc, "3 功能清单", 1)
    add_body(doc, "概览本次需求范围，功能项应与后续功能详细描述逐项对应。")
    add_body(doc, "注：功能清单用于概览本次需求范围，具体需求内容及验收规则以对应功能的详细描述为准。", indent=False)
    add_heading(doc, "4 功能详细描述", 1)
    add_heading(doc, "4.1 功能名称", 2)
    add_heading(doc, "4.1.1 业务规则或子场景", 3)
    add_heading(doc, "4.1.1.1 具体规则", 4)
    for item in (
        "功能说明：描述触发条件、适用角色、操作行为、业务规则、处理结果及边界。",
        "前置条件/权限：",
        "操作与系统反馈：",
        "业务规则/异常处理：",
        "验收标准：前置条件……；执行操作……；预期结果……。",
    ):
        add_body(doc, item)

    for title_text, body_text in (
        ("5 范围与约束", "范围内：\n范围外："),
        ("6 流程与状态", "按需说明流程起点、角色/权限、操作、状态变化、分支、失败/恢复及结束条件。"),
        ("7 数据与字段规则", "按需说明字段含义、类型、必填、长度/精度、取值、默认值、校验和数据变化。"),
        ("8 依赖与风险", "记录已确认依赖、风险、影响及处理方式；未知项明确标记。"),
        ("9 验收标准", "每项验收均应包含明确前置条件/数据、操作和可观察、可判定的预期结果。"),
        ("10 待确认事项", "列出 UNKNOWN / CONFLICT / PROPOSED 项、影响及责任方；已解决项移除或转为确认结论。"),
    ):
        add_heading(doc, title_text, 1)
        add_body(doc, body_text)

    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.paragraph_format.first_line_indent = Pt(0)
    run = footer.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    separate = OxmlElement("w:fldChar")
    separate.set(qn("w:fldCharType"), "separate")
    text = OxmlElement("w:t")
    text.text = "1"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    for element in (begin, instr, separate, text, end):
        run._r.append(element)

    doc.core_properties.title = "产品需求文档（国内互联网企业通用风格）"
    doc.core_properties.subject = "PRD Word 模板；独立互联网通用文档风格"
    doc.core_properties.author = "PRD Design Assistant"
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="dist/PRD-国内互联网企业通用风格模板.docx")
    args = parser.parse_args()
    target = Path(args.output)
    build(target)
    print(f"Generated Word template: {target}")


if __name__ == "__main__":
    main()
