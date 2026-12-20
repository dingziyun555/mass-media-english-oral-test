# -*- coding: utf-8 -*-
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import build_common as B
import data_essay as E
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

OUT = OUT_DIR
WORD = "medium"

def hr(doc, color='143A5E', size=8):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(6)
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), str(size))
    bottom.set(qn('w:space'), '1'); bottom.set(qn('w:color'), color)
    pbdr.append(bottom); pPr.append(pbdr)
    return p

def bullet(doc, text, size=10.5, indent=0.75, color=None):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(indent); pf.first_line_indent = Cm(-0.45)
    pf.space_after = Pt(3); pf.line_spacing = 1.3
    r = p.add_run("\u2022  "); B.style_run(r, size, color=RGBColor(0x1F,0x63,0xA8))
    r2 = p.add_run(text); B.style_run(r2, size, color=color)
    return p

def add_line_with_marks(doc, text, size=11, bold=False, color=None, indent=0):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(indent); pf.space_after = Pt(2); pf.line_spacing = 1.35
    for kind, val in B.split_marks(text):
        if kind == "t":
            if val:
                r = p.add_run(val); B.style_run(r, size, bold, color=color)
        else:
            r = p.add_run(val); B.style_run(r, size, bold, color=color)
    return p

def build_essay():
    doc = B.setup_doc("essay")
    sec = doc.sections[0]
    B.add_header(sec, "Mass Media English  |  Optional - Oral Practice  |  Assignment")
    B.add_page_number_footer(sec, "How the Writer Found Her Agents")

    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(E.TITLE_EN); B.style_run(r, 17, bold=True, color=B.NAVY)
    p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(3)
    r = p2.add_run(E.TITLE_ZH); B.style_run(r, 13, bold=True, color=B.BLUE)
    p3 = doc.add_paragraph(); p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.paragraph_format.space_after = Pt(10)
    r = p3.add_run(E.SUBTITLE); B.style_run(r, 11, italic=True, color=B.GREY)
    hr(doc)

    rows = [[k, v] for k, v in E.META]
    t = doc.add_table(rows=0, cols=2); t.style = 'Table Grid'
    for k, v in rows:
        cells = t.add_row().cells
        cells[0].text = ""; cells[1].text = ""
        pp = cells[0].paragraphs[0]; pp.paragraph_format.space_after = Pt(2)
        rr = pp.add_run(k); B.style_run(rr, 10, bold=True, color=B.NAVY)
        B.shade(cells[0], 'EDF2F7')
        pp2 = cells[1].paragraphs[0]; pp2.paragraph_format.space_after = Pt(2)
        rr2 = pp2.add_run(v); B.style_run(rr2, 10)
        cells[0].width = Cm(3.2); cells[1].width = Cm(12.4)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    for kind, text in E.BODY:
        if kind == "h":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(9); p.paragraph_format.space_after = Pt(3)
            r = p.add_run(text); B.style_run(r, 12, bold=True, color=B.NAVY)
        else:
            p = doc.add_paragraph()
            pf = p.paragraph_format
            pf.first_line_indent = Cm(0.74); pf.space_after = Pt(5); pf.line_spacing = 1.4
            r = p.add_run(text); B.style_run(r, 11)

    doc.add_page_break()
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("Key Words and Expressions"); B.style_run(r, 13, bold=True, color=B.NAVY)
    hr(doc)
    B.build_table(doc, ["Word", "音标", "中文释义"], E.WORDS, widths=(4.0, 3.6, 8.0))

    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("附：课堂复述要点（60 秒版本，可直接背诵）"); B.style_run(r, 13, bold=True, color=B.NAVY)
    hr(doc)
    brief = [
      "She made a plan first: go to a cheap four-year college with a screenwriting department and write four good scripts.",
      "She used research: the Writer's Market (40,000 places to sell writing) and the Writers Guild list of literary agents.",
      "She wrote one short query letter and sent it to six of the ten agencies that welcome new writers; three weeks later she had her first agent.",
      "Her first agent was not good, but he sent her work out; a development executive then helped her find a second agent.",
      "Her own advice: ask development people for an opinion, not a sale, and ask them to recommend an agent who is taking new clients.",
      "Result: Bats was optioned, The Boy Who Eats Rocks was optioned by Tri Star, and her third script sold for one million dollars.",
    ]
    for x in brief:
        bullet(doc, x)
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8)
    r = p.add_run("一句话总结：计划 + 准备 + 调研 + 一封查询信 + 坚持 + 善用人脉，再加上真正的好作品——这就是她找到经纪人的全过程。")
    B.style_run(r, 11, bold=True, color=B.RED)

    path = os.path.join(OUT, "Assignment 1 - How the Writer Found Her Agents (Mass Media English).docx")
    doc.save(path)
    return path

if __name__ == "__main__":
    print(build_essay())
