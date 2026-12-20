# -*- coding: utf-8 -*-
import sys, os, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import build_common as B
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

WORK = WORK_DIR
OUT = OUT_DIR
NAVY = RGBColor(0x14, 0x3A, 0x5E)

def load(path):
    t = io_read(path)
    lines = [l for l in t.split(chr(10))]
    if lines and lines[0].startswith("Essay - Odyssey"):
        lines = lines[1:]
    lines = [l.rstrip() for l in lines if l.strip()]
    return lines

def io_read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

def mmss(sec):
    return "%02d:%02d" % (int(sec) // 60, int(sec) % 60)

def build_docx():
    doc = B.setup_doc("script")
    sec = doc.sections[0]
    B.add_header(sec, "Mass Media English  |  Optional-Oral Practice  |  Recording Script")
    B.add_page_number_footer(sec, "作业录音文案 · Odyssey of a New Writer")

    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("Optional-Oral Practice · 录音文案（两版）"); B.style_run(r, 16, bold=True, color=NAVY)
    p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(8)
    r = p2.add_run("According to the essay - Odyssey of a New Writer, how did the writer find her agents? (retell the process)")
    B.style_run(r, 10.5, italic=True, color=B.GREY)
    hr = doc.add_paragraph()
    pPr = hr._p.get_or_add_pPr()
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    pbdr = OxmlElement('w:pBdr'); bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), '8'); bottom.set(qn('w:space'), '1'); bottom.set(qn('w:color'), '143A5E')
    pbdr.append(bottom); pPr.append(pbdr)

    info = [
        ("作业名称", "Optional-Oral Practice（个人作业，不计入总成绩）"),
        ("题目", "According to the essay - Odyssey of a New Writer, how did the writer find her agents? (retell the process)"),
        ("课文出处", "Mass Media English, Unit 6 Film, 教材第 91-93 页"),
        ("提交内容", "两份：版本一完整版（书面提交 + 录音）、版本二精简版（口语提交 + 录音）"),
        ("录音文件", "Assignment-1-...-Version1-Full.mp3（沉稳男声，约 7 分钟）／Version2-Short.mp3（优雅女声，约 3.5 分钟）"),
        ("姓名 / 学号", "______________________________  /  ______________________________"),
    ]
    t = doc.add_table(rows=0, cols=2); t.style = 'Table Grid'
    for k, v in info:
        cells = t.add_row().cells
        cells[0].text = ""; cells[1].text = ""
        pp = cells[0].paragraphs[0]; pp.paragraph_format.space_after = Pt(2)
        rr = pp.add_run(k); B.style_run(rr, 10, bold=True, color=NAVY)
        B.shade(cells[0], 'EDF2F7')
        pp2 = cells[1].paragraphs[0]; pp2.paragraph_format.space_after = Pt(2)
        rr2 = pp2.add_run(v); B.style_run(rr2, 10)
        cells[0].width = Cm(2.6); cells[1].width = Cm(13.0)

    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(3)
    r = p.add_run("怎么用这两份"); B.style_run(r, 13, bold=True, color=NAVY)
    for x in [
      "版本一是完整书面版，词数接近作业要求的上限，用来提交文本；录音约 7 分钟，按老师要求可直接交。",
      "版本二是口语精简版，约 460 词、3 分半，讲完六个步骤就收尾，最适合口语作业或时间紧的时候用。",
      "两份录音可以直接播放，用来跟读、练发音和计时；文案每段前面标了时间点，方便你对着录音看进度。",
      "提交时把对应版本的英文正文粘进作业框（或者上传 docx/pdf），录音文件单独上传。",
    ]:
        pp = doc.add_paragraph()
        pf = pp.paragraph_format
        pf.left_indent = Cm(0.75); pf.first_line_indent = Cm(-0.45); pf.space_after = Pt(3); pf.line_spacing = 1.3
        rr = pp.add_run("•  "); B.style_run(rr, 10.5, color=RGBColor(0x1F,0x63,0xA8))
        rr2 = pp.add_run(x); B.style_run(rr2, 10.5)

    for idx, (fn, title, voice, note) in enumerate([
        ("voice_v1.txt", "版本一 · 完整书面版（约 975 词 / 录音约 7 分钟）", "沉稳男声 English_Trustworthy_Man", "六个步骤全部展开，结尾给出五点心得与两句补充。"),
        ("voice_v2.txt", "版本二 · 口语精简版（约 460 词 / 录音约 3 分半）", "优雅女声 English_Graceful_Lady", "同样六个步骤，但每步压到两三句，适合口语场合。"),
    ]):
        lines = load(os.path.join(WORK, fn))
        words = sum(len(l.split()) for l in lines)
        mins = words / 135.0
        doc.add_page_break()
        p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
        r = p.add_run(title); B.style_run(r, 13.5, bold=True, color=NAVY)
        p2 = doc.add_paragraph(); p2.paragraph_format.space_after = Pt(4)
        r = p2.add_run("录音声线：" + voice + "　｜　" + note); B.style_run(r, 10, color=B.GREY)

        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(4)
        r = p.add_run("逐段文案（带时间点，按 135 词/分钟估算）"); B.style_run(r, 11.5, bold=True, color=B.BLUE)
        t0 = 0.0
        for ln in lines:
            n = len(ln.split())
            seg = n / 135.0
            head = ln if len(ln) > 90 else ln
            pp = doc.add_paragraph()
            pf = pp.paragraph_format
            pf.left_indent = Cm(2.3); pf.first_line_indent = Cm(-2.3); pf.space_after = Pt(6); pf.line_spacing = 1.4
            rt = pp.add_run("[%s-%s]  " % (mmss(t0), mmss(t0 + seg))); B.style_run(rt, 9, bold=True, color=RGBColor(0x1F,0x63,0xA8))
            rr = pp.add_run(head); B.style_run(rr, 11)
            t0 += seg
        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6)
        r = p.add_run("合计约 %d 词 ｜ 朗读约 %.1f 分钟（时间点仅供练习参考）" % (words, mins))
        B.style_run(r, 9.5, italic=True, color=B.GREY)

    doc.add_page_break()
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("附：书面提交稿（与第一版作业文档同内容，可直接誊写提交）"); B.style_run(r, 13, bold=True, color=NAVY)
    import data_essay as E
    for kind, text in E.BODY:
        if kind == "h":
            pp = doc.add_paragraph(); pp.paragraph_format.space_before = Pt(8); pp.paragraph_format.space_after = Pt(3)
            rr = pp.add_run(text); B.style_run(rr, 11.5, bold=True, color=NAVY)
        else:
            pp = doc.add_paragraph()
            pf = pp.paragraph_format
            pf.first_line_indent = Cm(0.74); pf.space_after = Pt(5); pf.line_spacing = 1.4
            rr = pp.add_run(text); B.style_run(rr, 11)
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8)
    r = p.add_run("关键词表（原文引用的核心词）"); B.style_run(r, 12, bold=True, color=NAVY)
    B.build_table(doc, ["Word", "音标", "中文释义"], E.WORDS, widths=(4.0, 3.6, 8.0))

    path = os.path.join(OUT, "Assignment 1 - Recording Script 文案（两版）.docx")
    doc.save(path)
    return path

if __name__ == "__main__":
    print(build_docx())
