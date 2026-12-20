# -*- coding: utf-8 -*-
import sys, re, json, html, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

import data_essay as E
import data_dlg_a as DA
import data_dlg_b as DB

ALL_DLG = DA.DIALOGUES + DB.DIALOGUES

NAVY   = RGBColor(0x14, 0x3A, 0x5E)
BLUE   = RGBColor(0x1F, 0x63, 0xA8)
RED    = RGBColor(0xA8, 0x3A, 0x2A)
GREY   = RGBColor(0x5A, 0x5A, 0x5A)
IPA_C  = RGBColor(0x0F, 0x7B, 0x6C)
EN_FONT = "Times New Roman"
CJK_FONT = "宋体"

def style_run(run, size=11, bold=False, italic=False, color=None, font=EN_FONT, cjk=CJK_FONT):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.name = font
    if color is not None:
        run.font.color.rgb = color
    rPr = run._element.get_or_add_rPr()
    rf = rPr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rPr.append(rf)
    rf.set(qn('w:ascii'), font); rf.set(qn('w:hAnsi'), font); rf.set(qn('w:eastAsia'), cjk)

def shade(par_or_cell, hexcolor):
    el = OxmlElement('w:shd')
    el.set(qn('w:val'), 'clear'); el.set(qn('w:color'), 'auto'); el.set(qn('w:fill'), hexcolor)
    if hasattr(par_or_cell, '_tc'):
        par_or_cell._tc.get_or_add_tcPr().append(el)
    else:
        par_or_cell._p.get_or_add_pPr().append(el)

def para(doc, text="", size=11, bold=False, italic=False, color=None, align=None,
         space_before=0, space_after=4, line=1.35, indent=0, first_line=0):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(space_before); pf.space_after = Pt(space_after)
    pf.line_spacing = line
    if indent: pf.left_indent = Cm(indent)
    if first_line: pf.first_line_indent = Cm(first_line)
    if align is not None: p.alignment = align
    if text:
        r = p.add_run(text); style_run(r, size, bold, italic, color)
    return p

def add_page_number_footer(section, left_text):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(left_text + "    |    ")
    style_run(r, 8.5, color=GREY)
    r2 = p.add_run()
    style_run(r2, 8.5, color=GREY)
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), 'PAGE')
    t = OxmlElement('w:t'); t.text = "1"
    fld.append(t); r2._element.addnext(fld)
    r3 = p.add_run(" / ")
    style_run(r3, 8.5, color=GREY)
    r4 = p.add_run()
    style_run(r4, 8.5, color=GREY)
    fld2 = OxmlElement('w:fldSimple'); fld2.set(qn('w:instr'), 'NUMPAGES')
    t2 = OxmlElement('w:t'); t2.text = "1"
    fld2.append(t2); r4._element.addnext(fld2)

def add_header(section, text):
    hp = section.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = hp.add_run(text)
    style_run(r, 8.5, color=GREY)

def setup_doc(title):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0); sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.2); sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.4); sec.right_margin = Cm(2.2)
    st = doc.styles['Normal']
    st.font.name = EN_FONT; st.font.size = Pt(11)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), CJK_FONT)
    return doc

def build_table(doc, headers, rows, widths=(4.2, 3.4, 8.4)):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]; p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h); style_run(r, 10, bold=True, color=RGBColor(0xFF,0xFF,0xFF))
        shade(hdr[i], '143A5E')
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]; p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.2
            bold = (i == 0 and len(headers) == 3 and headers[0] == "Word")
            r = p.add_run(str(v)); style_run(r, 10, bold=bold)
    for r_ in t.rows:
        for i, c in enumerate(r_.cells):
            c.width = Cm(widths[i])
    return t

# ---------- 标记词解析 ----------
OPEN = "\u27e6"
CLOSE = "\u27e7"

def split_marks(text):
    out = []
    i = 0
    while True:
        a = text.find(OPEN, i)
        if a < 0:
            out.append(("t", text[i:]))
            break
        if a > i:
            out.append(("t", text[i:a]))
        b = text.find(CLOSE, a + 1)
        if b < 0:
            b = len(text)
        out.append(("m", text[a+1:b]))
        i = b + 1
    return out

def plain(text):
    return "".join(v for k, v in split_marks(text))

def lookup(tok, wmap):
    t = tok.lower().strip()
    if t in wmap: return wmap[t]
    for k, v in wmap.items():
        if k.lower().startswith(t) or t.startswith(k.lower()):
            return v
    return None
