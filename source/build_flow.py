# -*- coding: utf-8 -*-
import sys, os, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import build_common as B
import data_flow as F
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

OUT = OUT_DIR
SPK_COLOR = {"A": RGBColor(0x1F, 0x63, 0xA8), "B": RGBColor(0xA8, 0x3A, 0x2A)}
OPEN, CLOSE = chr(0x27e6), chr(0x27e7)

def total_words():
    n = sum(len(t.split()) for _, t in F.INTRO) + sum(len(t.split()) for _, t in F.CLOSING)
    for b in F.BLOCKS:
        n += sum(len(t.split()) for _, t in b["lines"])
    return n

def hr(doc, after=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(after)
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr'); bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), '8')
    bottom.set(qn('w:space'), '1'); bottom.set(qn('w:color'), '143A5E')
    pbdr.append(bottom); pPr.append(pbdr)

def bullets(doc, items, size=10.5):
    for x in items:
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Cm(0.75); pf.first_line_indent = Cm(-0.45)
        pf.space_after = Pt(3); pf.line_spacing = 1.3
        r = p.add_run("\u2022  "); B.style_run(r, size, color=RGBColor(0x1F,0x63,0xA8))
        r2 = p.add_run(x); B.style_run(r2, size)

def gloss(doc, tokens, wmap):
    seen = []
    for tok in tokens:
        ent = B.lookup(tok, wmap)
        if ent is None: continue
        if any(e[0].lower() == ent[0].lower() for e in seen): continue
        seen.append(ent)
    if not seen: return
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(1.15); pf.space_after = Pt(7); pf.line_spacing = 1.25
    r = p.add_run("\u6ce8  "); B.style_run(r, 9, bold=True, color=RGBColor(0x0F,0x7B,0x6C))
    for i, (w, ipa, zh) in enumerate(seen):
        if i:
            rr = p.add_run("   \u00b7   "); B.style_run(rr, 9, color=RGBColor(0x9A,0xA5,0xB0))
        r1 = p.add_run(w); B.style_run(r1, 9, bold=True, color=RGBColor(0x33,0x33,0x33))
        r2 = p.add_run(" " + ipa); B.style_run(r2, 9, color=RGBColor(0x0F,0x7B,0x6C))
        r3 = p.add_run("  " + zh); B.style_run(r3, 9, color=RGBColor(0x44,0x44,0x44))
    B.shade(p, 'F7F9FB')

def line_para(doc, spk, text, wmap):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(1); pf.line_spacing = 1.35
    r0 = p.add_run(spk + ":  "); B.style_run(r0, 11, bold=True, color=SPK_COLOR[spk])
    toks = []
    for kind, val in B.split_marks(text):
        if kind == "t":
            if val:
                r = p.add_run(val); B.style_run(r, 11)
        else:
            toks.append(val)
            r = p.add_run(val); B.style_run(r, 11)
            ent = B.lookup(val, wmap)
            if ent:
                rp = p.add_run(" " + ent[1]); B.style_run(rp, 9, color=RGBColor(0x0F,0x7B,0x6C))
    gloss(doc, toks, wmap)

def build_docx():
    doc = B.setup_doc("flow")
    sec = doc.sections[0]
    B.add_header(sec, "Mass Media English  |  Oral Exam 2026  |  One Continuous Script")
    B.add_page_number_footer(sec, "通稿版双人对话 · 传媒英语口语期末")
    tw = total_words()

    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("口语期末考试 · 通稿版双人对话（六个话题连成一篇）"); B.style_run(r, 16.5, bold=True, color=B.NAVY)
    p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(8)
    r = p2.add_run("One Continuous Script for All Six Topics"); B.style_run(r, 10.5, italic=True, color=B.GREY)
    hr(doc)

    info = [
        ("适用教材", "Mass Media English（传媒英语，高等教育出版社）"),
        ("考试范围", "Unit 1 / Unit 2 / Unit 4 / Unit 5 / Unit 6 / SF and Technologies"),
        ("通稿结构", "六个话题连成一篇连续对话；抽到哪题，就从对应小节第一句开始演"),
        ("总词数", "正文 %d 词（不含注释与词汇表）；每节约 260–315 词，约 2.1–2.5 分钟" % tw),
        ("考场用法", "演完抽到的那一节若时间不够，就顺着过渡句演下一节，自然演到 4–5 分钟"),
        ("姓名 / 学号", "______________________________  /  ______________________________"),
    ]
    t = doc.add_table(rows=0, cols=2); t.style = 'Table Grid'
    for k, v in info:
        cells = t.add_row().cells
        cells[0].text = ""; cells[1].text = ""
        pp = cells[0].paragraphs[0]; pp.paragraph_format.space_after = Pt(2)
        rr = pp.add_run(k); B.style_run(rr, 10, bold=True, color=B.NAVY)
        B.shade(cells[0], 'EDF2F7')
        pp2 = cells[1].paragraphs[0]; pp2.paragraph_format.space_after = Pt(2)
        rr2 = pp2.add_run(v); B.style_run(rr2, 10)
        cells[0].width = Cm(3.0); cells[1].width = Cm(12.6)

    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(3)
    r = p.add_run("记忆地图：只背这一张就够"); B.style_run(r, 13, bold=True, color=B.NAVY)
    hr(doc, after=4)
    bullets(doc, [
        "每一节都是同一个结构：提问句 → 分点回答 → 例子 → 收尾一句。只要记住“起头句 + 4 个关键词”，中间的话可以临场说。",
        "抽到第 N 题，就从★第 N 节的第一句开始；两人分工：A 提问、B 阐述，说到第二节互换。",
        "小节与小节之间已经写好过渡句，直接顺着念下去就行，不用另想连接词。",
        "忘词时先说“注：”那一行的中文提示词，再接着往下说，不会冷场。",
    ])
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(3)
    r = p.add_run("记忆地图 Memory Map"); B.style_run(r, 12, bold=True, color=B.NAVY)
    hr(doc, after=4)
    rows = []
    for b in F.BLOCKS:
        first = B.plain(b["lines"][0][1])
        w = sum(len(t.split()) for _, t in b["lines"])
        rows.append(["★ 第 %d 节\n%s" % (b["no"], b["unit"]),
                     first,
                     b["anchors"],
                     "%d 词\n约 %.1f 分钟" % (w, w / 125.0)])
    tb = doc.add_table(rows=1, cols=4); tb.style = 'Table Grid'
    hdr = tb.rows[0].cells
    for i, h in enumerate(["小节", "起头句（背这一句）", "四个关键词", "篇幅"]):
        hdr[i].text = ""
        pp = hdr[i].paragraphs[0]; pp.paragraph_format.space_after = Pt(2)
        rr = pp.add_run(h); B.style_run(rr, 9.5, bold=True, color=RGBColor(0xFF,0xFF,0xFF))
        B.shade(hdr[i], '143A5E')
    for row in rows:
        cells = tb.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            first = True
            for seg in v.split("\n"):
                pp = cells[i].paragraphs[0] if first else cells[i].add_paragraph()
                first = False
                pp.paragraph_format.space_after = Pt(1); pp.paragraph_format.line_spacing = 1.2
                rr = pp.add_run(seg); B.style_run(rr, 9.5, bold=(i == 0))
        cells[0].width = Cm(3.0); cells[1].width = Cm(5.6); cells[2].width = Cm(5.4); cells[3].width = Cm(2.0)

    doc.add_page_break()
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run("提词卡（可单独打印这一页带上考场）"); B.style_run(r, 14, bold=True, color=B.NAVY)
    p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(8)
    r = p2.add_run("Cue Card · 只看起头句和关键词"); B.style_run(r, 10, italic=True, color=B.GREY)
    hr(doc, after=6)
    for b in F.BLOCKS:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(2)
        r = p.add_run("★ 第 %d 节 · %s" % (b["no"], b["topic_zh"])); B.style_run(r, 11, bold=True, color=B.NAVY)
        p2 = doc.add_paragraph(); p2.paragraph_format.space_after = Pt(2); p2.paragraph_format.left_indent = Cm(0.5)
        r = p2.add_run("起头句：" + B.plain(b["lines"][0][1])); B.style_run(r, 10.5)
        p3 = doc.add_paragraph(); p3.paragraph_format.space_after = Pt(2); p3.paragraph_format.left_indent = Cm(0.5)
        r = p3.add_run("关键词：" + b["anchors"]); B.style_run(r, 10.5, bold=True, color=B.BLUE)
        p4 = doc.add_paragraph(); p4.paragraph_format.space_after = Pt(2); p4.paragraph_format.left_indent = Cm(0.5)
        r = p4.add_run("收尾句：" + B.plain(b["lines"][-1][1])); B.style_run(r, 10)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
    r = p.add_run("救场句（忘词就说这句，然后接下面的关键词）"); B.style_run(r, 12, bold=True, color=B.NAVY)
    hr(doc, after=4)
    for x in F.RESCUE:
        p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2); p.paragraph_format.left_indent = Cm(0.5)
        r = p.add_run(x); B.style_run(r, 10.5, italic=True, color=RGBColor(0x44,0x44,0x44))

    doc.add_page_break()
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("通稿正文 The Script"); B.style_run(r, 13, bold=True, color=B.NAVY)
    hr(doc, after=6)
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("开场 Opening"); B.style_run(r, 11.5, bold=True, color=B.NAVY)
    for spk, text in F.INTRO:
        line_para(doc, spk, text, {})

    for b in F.BLOCKS:
        wmap = {w[0].lower(): w for w in b["words"]}
        w = sum(len(t.split()) for _, t in b["lines"])
        doc.add_paragraph().paragraph_format.space_after = Pt(2)
        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(2)
        r = p.add_run("★ 第 %d 节 ｜ %s" % (b["no"], b["unit"])); B.style_run(r, 12.5, bold=True, color=B.NAVY)
        p2 = doc.add_paragraph(); p2.paragraph_format.space_after = Pt(2)
        r = p2.add_run(b["topic_en"] + "  —  " + b["topic_zh"]); B.style_run(r, 10.5, bold=True, color=B.BLUE)
        p3 = doc.add_paragraph(); p3.paragraph_format.space_after = Pt(4)
        r = p3.add_run("题目：" + b["question"]); B.style_run(r, 9.5, italic=True, color=B.GREY)
        for spk, text in b["lines"]:
            line_para(doc, spk, text, wmap)
        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(3)
        r = p.add_run("本节词汇表 Vocabulary"); B.style_run(r, 10.5, bold=True, color=B.NAVY)
        B.build_table(doc, ["Word", "音标", "中文释义"], b["words"], widths=(4.0, 3.6, 8.0))
        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4)
        r = p.add_run("本节 %d 词 ｜ 约 %.1f 分钟 ｜ 关键词：%s" % (w, w / 125.0, b["anchors"]))
        B.style_run(r, 9.5, italic=True, color=B.GREY)

    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("结尾 Closing"); B.style_run(r, 11.5, bold=True, color=B.NAVY)
    for spk, text in F.CLOSING:
        line_para(doc, spk, text, {})

    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(3)
    r = p.add_run("考场提示"); B.style_run(r, 12.5, bold=True, color=B.NAVY)
    hr(doc, after=4)
    bullets(doc, [
        "只演抽到的那一节：约 2.1–2.5 分钟；如果老师说时间不够，顺着过渡句演下一节，合计 4–5 分钟正好。",
        "两人分工：A 负责提问和过渡句，B 负责分点回答；第二节开始交换角色。",
        "每节先给“关键词”再给例子，先说课文观点再展开，考官能听出你读的是课文。",
        "不要背课文原句，背“起头句 + 关键词 + 一个例子”就够了；原文引用只保留 McLuhan 那一句。",
        "语速按 125 词/分钟控制，每句读完停半秒，留出接话时间。",
    ])

    path = os.path.join(OUT, "Oral Test 2026 - One Continuous Script (通稿版).docx")
    doc.save(path)
    return path

if __name__ == "__main__":
    print(build_docx())
