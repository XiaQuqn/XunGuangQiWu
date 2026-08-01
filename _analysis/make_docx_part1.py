# -*- coding: utf-8 -*-
import sys
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

DEST = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\尚鹏飞\Documents\循光栖物网站 2\_analysis\诊断报告-循光栖物.docx"

doc = Document()
style = doc.styles["Normal"]
style.font.name = "微软雅黑"
style.font.size = Pt(10)
style.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
style.paragraph_format.space_after = Pt(4)
style.paragraph_format.line_spacing = 1.25

section = doc.sections[0]
section.top_margin = Cm(2)
section.bottom_margin = Cm(2)
section.left_margin = Cm(2.5)
section.right_margin = Cm(2.5)

def set_cell_font(cell, text, bold=False, size=Pt(9), color=None, align=None):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(text)
    run.font.name = "微软雅黑"
    run.font.size = size
    run.font.bold = bold
    run.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    if color:
        run.font.color.rgb = color
    if align is not None:
        p.alignment = align

def shade_cells(row, color="D9E2F3"):
    for cell in row.cells:
        shading = cell._element.get_or_add_tcPr()
        shd = shading.makeelement(qn("w:shd"), {qn("w:fill"): color, qn("w:val"): "clear"})
        shading.append(shd)

def add_title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(12)
    run = p.add_run(text)
    run.font.name = "微软雅黑"
    run.font.size = Pt(18)
    run.font.bold = True
    run.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

def add_h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run(text)
    run.font.name = "微软雅黑"
    run.font.size = Pt(14)
    run.font.bold = True
    run.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

def add_h2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.name = "微软雅黑"
    run.font.size = Pt(12)
    run.font.bold = True
    run.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

def add_para(text, bold=False, italic=False, size=Pt(10)):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = "微软雅黑"
    run.font.size = size
    run.font.bold = bold
    run.font.italic = italic
    run.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
    return p

def add_bullet(text):
    p = doc.add_paragraph(style="List Bullet")
    p.clear()
    run = p.add_run(text)
    run.font.name = "微软雅黑"
    run.font.size = Pt(10)
    run.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

def make_table(headers, rows, col_widths=None):
    tbl = doc.add_table(rows=1+len(rows), cols=len(headers))
    tbl.alignment = 1
    tbl.style = "Table Grid"
    for i, h in enumerate(headers):
        set_cell_font(tbl.rows[0].cells[i], h, bold=True, size=Pt(9), color=RGBColor(0xFF,0xFF,0xFF))
    shade_cells(tbl.rows[0], "4472C4")
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            set_cell_font(tbl.rows[r+1].cells[c], str(val), size=Pt(8.5))
    if col_widths:
        for i, w in enumerate(col_widths):
            for row in tbl.rows:
                row.cells[i].width = Inches(w)
    return tbl

print("Functions loaded OK")
