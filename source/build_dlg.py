# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import build_common as B
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

OUT = OUT_DIR
SPK_COLOR = {"A": RGBColor(0x1F, 0x63, 0xA8), "B": RGBColor(0xA8, 0x3A, 0x2A)}

def hr(doc, color='143A5E', size=8, after=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(after)
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr'); bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), str(size))
    bottom.set(qn('w:space'), '1'); bottom.set(qn('w:color'), color)
    pbdr.append(bottom); pPr.append(pbdr)
    return p

def box(doc, lines, fill='F2F6FA', size=10, border='D6E0EA'):
    t = doc.add_table(rows=1, cols=1); t.style = 'Table Grid'
    c = t.rows[0].cells[0]; c.text = ""
    B.shade(c, fill)
    first = True
    for ln, bold, color in lines:
        p = c.paragraphs[0] if first else c.add_paragraph()
        first = False
        p.paragraph_format.space_after = Pt(2); p.paragraph_format.line_spacing = 1.3
        r = p.add_run(ln); B.style_run(r, size, bold, color=color)
    c.width = Cm(16.0)
    return t

def gloss_line(doc, tokens, wmap):
    seen = []
    for tok in tokens:
        ent = B.lookup(tok, wmap)
        if ent is None: continue
        if ent[0].lower() in [s[0].lower() for s in seen]: continue
        seen.append(ent)
    if not seen: return
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(1.15); pf.space_after = Pt(7); pf.line_spacing = 1.25
    r = p.add_run("注  "); B.style_run(r, 9, bold=True, color=RGBColor(0x0F,0x7B,0x6C))
    for i, (w, ipa, zh) in enumerate(seen):
        if i:
            rr = p.add_run("   ·   "); B.style_run(rr, 9, color=RGBColor(0x9A,0xA5,0xB0))
        r1 = p.add_run(w); B.style_run(r1, 9, bold=True, color=RGBColor(0x33,0x33,0x33))
        r2 = p.add_run(" " + ipa); B.style_run(r2, 9, color=RGBColor(0x0F,0x7B,0x6C))
        r3 = p.add_run("  " + zh); B.style_run(r3, 9, color=RGBColor(0x44,0x44,0x44))
    B.shade(p, 'F7F9FB')

def dialogue_line(doc, spk, text, wmap):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(1); pf.line_spacing = 1.35; pf.left_indent = Cm(0.0)
    r0 = p.add_run(spk + ":  "); B.style_run(r0, 11, bold=True, color=SPK_COLOR[spk])
    tokens = []
    for kind, val in B.split_marks(text):
        if kind == "t":
            if val:
                r = p.add_run(val); B.style_run(r, 11)
        else:
            tokens.append(val)
            r = p.add_run(val); B.style_run(r, 11)
            ent = B.lookup(val, wmap)
            if ent:
                rp = p.add_run(" " + ent[1]); B.style_run(rp, 9, color=RGBColor(0x0F,0x7B,0x6C))
    gloss_line(doc, tokens, wmap)

def build():
    doc = B.setup_doc("dlg")
    sec = doc.sections[0]
    B.add_header(sec, "Mass Media English  |  Oral Exam 2026  |  Pair Dialogues")
    B.add_page_number_footer(sec, "双人对话准备稿 · 传媒英语口语期末")

    total_words = 0
    for d in B.ALL_DLG:
        total_words += sum(len(t.split()) for _, t in d["lines"])

    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("传媒英语 · 口语期末考试 双人对话准备稿"); B.style_run(r, 17, bold=True, color=B.NAVY)
    p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(2)
    r = p2.add_run("Pair Dialogue Scripts for the Optional Oral Test (2026)"); B.style_run(r, 11, italic=True, color=B.GREY)
    p3 = doc.add_paragraph(); p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.paragraph_format.space_after = Pt(8)
    r = p3.add_run("适用教材：Mass Media English（传媒英语，高等教育出版社）"); B.style_run(r, 10.5, color=B.GREY)
    hr(doc)

    info = [
        ("考试范围", "Unit 1 / Unit 2 / Unit 4 / Unit 5 / Unit 6 / SF and Technologies（共 6 个题目）"),
        ("题型与时长", "双人对话 3–5 分钟；每篇约 475–620 词，按 125 词/分钟计约 4 分钟"),
        ("语言难度", "以 3000–4000 频次段的常用词为主；句子短、口语化，便于朗读"),
        ("全文词数", "本稿 6 篇对话正文合计 %d 词（不含注释与词汇表）" % total_words),
        ("姓名 / 学号", "______________________________   /   ______________________________"),
        ("班级 / 日期", "______________________________   /   ______________________________"),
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
        cells[0].width = Cm(3.4); cells[1].width = Cm(12.2)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(3)
    r = p.add_run("使用说明"); B.style_run(r, 13, bold=True, color=B.NAVY)
    hr(doc, after=4)
    for x in [
        "每篇为 A、B 两个角色的完整对话，考场中两人分工朗读即可，A/B 角色可互换。",
        "正文中的重难词后面用小字标出国际音标；每句下方的灰色小字是本句重难词的中文释义，方便提词时快速回忆。",
        "每篇末尾附“本篇词汇表”（词 / 音标 / 释义），考前可直接照着复习，不必临场想词。",
        "“原文要点”给出的是课文原文的观点，考试时先说要点、再用自己的话展开，会显得更有依据。",
        "括号里的中文（涉及的中文品牌、影片名）不必翻译成英文，直接读英文名或拼音均可。",
    ]:
        bullet_line(doc, x)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(3)
    r = p.add_run("目录"); B.style_run(r, 13, bold=True, color=B.NAVY)
    hr(doc, after=4)
    for d in B.ALL_DLG:
        wcount = sum(len(x.split()) for _, x in d["lines"])
        mins = wcount / 125.0
        bullet_line(doc, "对话 %d ｜ %s —— %s（%d 词，约 %.1f 分钟）" % (d["no"], d["unit"], d["topic_en"], wcount, mins))

    for idx, d in enumerate(B.ALL_DLG):
        doc.add_page_break()
        wmap = {w[0].lower(): w for w in d["words"]}
        wcount = sum(len(x.split()) for _, x in d["lines"])

        p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(3)
        r = p.add_run("对话 %d ｜ %s" % (d["no"], d["unit"])); B.style_run(r, 13.5, bold=True, color=B.NAVY)
        p2 = doc.add_paragraph(); p2.paragraph_format.space_after = Pt(4)
        r = p2.add_run(d["topic_en"] + "  —  " + d["topic_zh"]); B.style_run(r, 11.5, bold=True, color=B.BLUE)
        hr(doc, after=6)

        box(doc, [
            ("题目 Question", True, B.NAVY),
            (d["question_en"], False, None),
            ("中文题意：见上。答题时先给“原文要点”，再展开说明。", False, B.GREY),
        ])
        doc.add_paragraph().paragraph_format.space_after = Pt(2)

        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(3)
        r = p.add_run("原文要点（答题提示）"); B.style_run(r, 11.5, bold=True, color=B.NAVY)
        for kp in d["key_points"]:
            bullet_line(doc, kp, size=10)

        doc.add_paragraph().paragraph_format.space_after = Pt(2)
        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(4)
        r = p.add_run("对话正文 Dialogue"); B.style_run(r, 11.5, bold=True, color=B.NAVY)
        for spk, text in d["lines"]:
            dialogue_line(doc, spk, text, wmap)

        doc.add_paragraph().paragraph_format.space_after = Pt(2)
        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(3)
        r = p.add_run("本篇词汇表 Vocabulary"); B.style_run(r, 11.5, bold=True, color=B.NAVY)
        B.build_table(doc, ["Word", "音标", "中文释义"], d["words"], widths=(4.0, 3.6, 8.0))

        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(5)
        r = p.add_run("本篇 %d 词 ｜ %d 个回合 ｜ 预计朗读约 %.1f 分钟 ｜ 建议 A 提问、B 阐述，第 2 段互换" % (wcount, len(d["lines"]), wcount / 125.0))
        B.style_run(r, 9.5, italic=True, color=B.GREY)
        if d.get("trim"):
            p2 = doc.add_paragraph()
            p2.paragraph_format.space_before = Pt(2); p2.paragraph_format.space_after = Pt(4)
            r2 = p2.add_run("裁剪提示：" + d["trim"])
            B.style_run(r2, 9.5, italic=True, color=B.RED)

    doc.add_page_break()
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("考场搭档小贴士"); B.style_run(r, 13, bold=True, color=B.NAVY)
    hr(doc, after=4)
    for x in [
        "时间分配：开场 30 秒说明题目与课文要点，中间 3 分钟对话，结尾 30 秒总结一句。",
        "语速控制：每句读完停半秒，给搭档接话的时间；生僻词放慢，重读词读轻快。",
        "临场救场：忘词时可以说 “Let me put it another way…” 或 “The article says…” 重新起头。",
        "务必提到教材依据：每题至少引用一处课文原话或观点，例如 McLuhan 的 “the medium is the message”。",
        "关于 SF and Technologies：本题不来自本教材 14 个单元，是课程补充题目，按科技公司从科幻汲灵感的通识思路作答即可。",
    ]:
        bullet_line(doc, x)

    path = os.path.join(OUT, "Oral Test 2026 - Pair Dialogue Scripts (Mass Media English).docx")
    doc.save(path)
    return path

def bullet_line(doc, text, size=10.5, indent=0.75):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(indent); pf.first_line_indent = Cm(-0.45)
    pf.space_after = Pt(3); pf.line_spacing = 1.3
    r = p.add_run("\u2022  "); B.style_run(r, size, color=RGBColor(0x1F,0x63,0xA8))
    r2 = p.add_run(text); B.style_run(r2, size)
    return p

if __name__ == "__main__":
    print(build())
