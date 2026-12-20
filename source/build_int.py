# -*- coding: utf-8 -*-
import sys, os, html
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import build_common as B
import data_int as I
import build_flow as BF
import build_flow_html as BH
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

OUT = OUT_DIR
NAVY = RGBColor(0x14, 0x3A, 0x5E)

def marks_per_dialogue():
    sets = {}
    for d in I.DIALOGUES:
        s = set()
        for _, t in d["lines"]:
            for k, v in B.split_marks(t):
                if k == "m":
                    s.add(v.lower())
        sets[d["no"]] = s
    return sets

SETS = marks_per_dialogue()

def repeats_of(word):
    out = []
    for no, s in sorted(SETS.items()):
        if word.lower() in s:
            out.append(no)
    return out

def word_info(word):
    for d in I.DIALOGUES:
        for w, ipa, zh in d["words"]:
            if w.lower() == word.lower():
                return w, ipa, zh
    return word, "", ""

def build_docx():
    total = sum(sum(len(t.split()) for _, t in d["lines"]) for d in I.DIALOGUES)
    doc = B.setup_doc("int")
    sec = doc.sections[0]
    B.add_header(sec, "Mass Media English  |  Oral Exam 2026  |  Six Topics in One Script")
    B.add_page_number_footer(sec, "口语整合稿 · 六个话题 · 每篇独立可用")

    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("口语期末考试 · 六个话题整合稿（每篇单独可用）"); B.style_run(r, 16, bold=True, color=NAVY)
    p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(8)
    r = p2.add_run("Six Topics in One Document · Each Part Stands on Its Own"); B.style_run(r, 10.5, italic=True, color=B.GREY)
    BF.hr(doc)

    info = [
        ("适用教材", "Mass Media English（传媒英语，高等教育出版社）"),
        ("考试范围", "Unit 1 / Unit 2 / Unit 4 / Unit 5 / Unit 6 / SF and Technologies（六个话题全在本文档内）"),
        ("怎么用", "抽到哪题，就翻到那一页，从该页第一句开始演；每一页都是完整的一篇，不需要别的页配合"),
        ("总词数", "六篇正文合计 %d 词；单篇 288–360 词，朗读约 2.3–2.9 分钟" % total),
        ("记忆设计", "六篇复用同一套 13 句固定句式；反复出现的词（article、example、audience…）在词汇表里标出复现篇数"),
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
    r = p.add_run("六篇一览"); B.style_run(r, 13, bold=True, color=NAVY)
    BF.hr(doc, after=4)
    rows = ""
    for d in I.DIALOGUES:
        w = sum(len(t.split()) for _, t in d["lines"])
        rows += ("<tr><td><b>第 %d 题 ｜ %s</b></td><td>%s</td><td>%d 词</td><td>约 %.1f 分钟</td></tr>"
                 % (d["no"], html.escape(d["unit"]), html.escape(d["zh"]), w, w / 125.0))
    tb = doc.add_table(rows=1, cols=4); tb.style = 'Table Grid'
    hdr = tb.rows[0].cells
    for i, h in enumerate(["单元", "话题", "篇幅", "朗读时长"]):
        hdr[i].text = ""
        pp = hdr[i].paragraphs[0]; pp.paragraph_format.space_after = Pt(2)
        rr = pp.add_run(h); B.style_run(rr, 9.5, bold=True, color=RGBColor(0xFF,0xFF,0xFF))
        B.shade(hdr[i], '143A5E')
    for row in rows.split("</tr>")[:-1]:
        cells = tb.add_row().cells
        for i, v in enumerate(row.replace("<tr>", "").split("</td>")[:4]):
            cells[i].text = ""
            pp = cells[i].paragraphs[0]; pp.paragraph_format.space_after = Pt(1)
            rr = pp.add_run(v.replace("<b>", "").replace("</b>", "")); B.style_run(rr, 9.5)
        cells[0].width = Cm(3.4); cells[1].width = Cm(6.4); cells[2].width = Cm(2.2); cells[3].width = Cm(2.6)

    doc.add_page_break()
    for d in I.DIALOGUES:
        w = sum(len(t.split()) for _, t in d["lines"])
        wmap = {x[0].lower(): x for x in d["words"]}
        p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
        r = p.add_run("第 %d 题 ｜ %s  %s" % (d["no"], d["unit"], d["en"])); B.style_run(r, 13, bold=True, color=NAVY)
        p2 = doc.add_paragraph(); p2.paragraph_format.space_after = Pt(2)
        r = p2.add_run(d["zh"]); B.style_run(r, 11, bold=True, color=B.BLUE)
        p3 = doc.add_paragraph(); p3.paragraph_format.space_after = Pt(4)
        r = p3.add_run("原题：" + d["question"]); B.style_run(r, 9.5, italic=True, color=B.GREY)
        BF.hr(doc, after=5)

        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(3)
        r = p.add_run("记忆卡（只背这三行）"); B.style_run(r, 11.5, bold=True, color=NAVY)
        card = [("起头句：" + B.plain(d["lines"][0][1]), False, None),
                ("收尾句：" + B.plain(d["lines"][-1][1]), False, None),
                ("三个分点：first point ｜ second point ｜ third point", True, B.BLUE)]
        tb2 = doc.add_table(rows=1, cols=1); tb2.style = 'Table Grid'
        c = tb2.rows[0].cells[0]; c.text = ""
        B.shade(c, 'F2F6FA')
        first = True
        for txt, bold, color in card:
            pp = c.paragraphs[0] if first else c.add_paragraph()
            first = False
            pp.paragraph_format.space_after = Pt(2); pp.paragraph_format.line_spacing = 1.3
            rr = pp.add_run(txt); B.style_run(rr, 10, bold=bold, color=color)
        c.width = Cm(15.6)

        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(7); p.paragraph_format.space_after = Pt(3)
        r = p.add_run("原文要点（答题提示）"); B.style_run(r, 11.5, bold=True, color=NAVY)
        BF.bullets(doc, d["key_points"], size=10)

        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(7); p.paragraph_format.space_after = Pt(4)
        r = p.add_run("对话正文 Dialogue"); B.style_run(r, 11.5, bold=True, color=NAVY)
        for spk, text in d["lines"]:
            BF.line_para(doc, spk, text, wmap)

        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(5); p.paragraph_format.space_after = Pt(3)
        r = p.add_run("本篇词汇表（标“复现”的词在别的篇里也出现，见过一次就不用再记）"); B.style_run(r, 11.5, bold=True, color=NAVY)
        rows = ""
        for x, ipa, zh in d["words"]:
            rep = [n for n in sorted(SETS) if x.lower() in SETS[n] and n != d["no"]]
            note = ("　→ 复现：第 " + "、".join(str(n) for n in rep) + " 篇") if rep else ""
            rows += ("<tr><td class='w'>" + html.escape(x) + "</td><td class='ipa'>" + html.escape(ipa) +
                     "</td><td>" + html.escape(zh) + "</td><td>" + note + "</td></tr>")
        tb3 = doc.add_table(rows=1, cols=4); tb3.style = 'Table Grid'
        hdr = tb3.rows[0].cells
        for i, h in enumerate(["Word", "音标", "中文释义", "复现"]):
            hdr[i].text = ""
            pp = hdr[i].paragraphs[0]; pp.paragraph_format.space_after = Pt(2)
            rr = pp.add_run(h); B.style_run(rr, 9.5, bold=True, color=RGBColor(0xFF,0xFF,0xFF))
            B.shade(hdr[i], '143A5E')
        for row in rows.split("</tr>")[:-1]:
            cells = tb3.add_row().cells
            for i, v in enumerate(row.replace("<tr>", "").split("</td>")[:4]):
                cells[i].text = ""
                pp = cells[i].paragraphs[0]; pp.paragraph_format.space_after = Pt(1)
                rr = pp.add_run(v.replace("<b>", "").replace("</b>", "")); B.style_run(rr, 9.5)
            cells[0].width = Cm(3.4); cells[1].width = Cm(3.2); cells[2].width = Cm(5.4); cells[3].width = Cm(3.6)

        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(5)
        r = p.add_run("本篇 %d 词 ｜ %d 个回合 ｜ 朗读约 %.1f 分钟 ｜ A 提问 / B 阐述，说到第二节互换角色" % (w, len(d["lines"]), w / 125.0))
        B.style_run(r, 9.5, italic=True, color=B.GREY)

    doc.add_page_break()
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("附录一：六篇通用句式模板（背熟这一套，六篇都能套）"); B.style_run(r, 13, bold=True, color=NAVY)
    BF.hr(doc, after=4)
    tb4 = doc.add_table(rows=1, cols=2); tb4.style = 'Table Grid'
    hdr = tb4.rows[0].cells
    for i, h in enumerate(["轮次", "固定说法（六篇完全一样）"]):
        hdr[i].text = ""
        pp = hdr[i].paragraphs[0]; pp.paragraph_format.space_after = Pt(2)
        rr = pp.add_run(h); B.style_run(rr, 10, bold=True, color=RGBColor(0xFF,0xFF,0xFF))
        B.shade(hdr[i], '143A5E')
    template = [
        ("A 开场", "Let's begin with the ___ question: ___?"),
        ("B 开场", "Sure. According to the article, the answer has three parts. Let me take them one by one."),
        ("A", "Please go on."),
        ("B 分点一", "The first point is that / The first part is ___."),
        ("B 分点二", "The second point is that / The second part is ___."),
        ("B 分点三", "The third point is that / The third part is ___."),
        ("A", "Could you give an example?"),
        ("B", "Let me give you one concrete example. ___"),
        ("A", "And what do you think?"),
        ("B", "In my opinion, ___"),
        ("A", "So, in short, what is the answer?"),
        ("B", "So the short answer is: ___"),
        ("A", "Thank you. That's very clear."),
    ]
    for a, b_ in template:
        cells = tb4.add_row().cells
        for i, v in enumerate([a, b_]):
            cells[i].text = ""
            pp = cells[i].paragraphs[0]; pp.paragraph_format.space_after = Pt(1)
            rr = pp.add_run(v); B.style_run(rr, 9.5, bold=(i == 0))
        cells[0].width = Cm(2.6); cells[1].width = Cm(13.0)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("附录二：通用复现词表（两篇以上都出现，背一次就够）"); B.style_run(r, 13, bold=True, color=NAVY)
    BF.hr(doc, after=4)
    cnt = Counter()
    for no, s in SETS.items():
        for x in s:
            cnt[x] += 1
    tb5 = doc.add_table(rows=1, cols=4); tb5.style = 'Table Grid'
    hdr = tb5.rows[0].cells
    for i, h in enumerate(["Word", "音标", "中文释义", "出现在"]):
        hdr[i].text = ""
        pp = hdr[i].paragraphs[0]; pp.paragraph_format.space_after = Pt(2)
        rr = pp.add_run(h); B.style_run(rr, 9.5, bold=True, color=RGBColor(0xFF,0xFF,0xFF))
        B.shade(hdr[i], '143A5E')
    for word, n in sorted(cnt.items(), key=lambda x: (-x[1], x[0])):
        if n < 2:
            continue
        w0, ipa, zh = word_info(word)
        nums = repeats_of(word)
        cells = tb5.add_row().cells
        for i, v in enumerate([w0, ipa, zh, "第 " + "、".join(str(x) for x in nums) + " 篇"]):
            cells[i].text = ""
            pp = cells[i].paragraphs[0]; pp.paragraph_format.space_after = Pt(1)
            rr = pp.add_run(v); B.style_run(rr, 9.5, bold=(i == 0))
        cells[0].width = Cm(3.4); cells[1].width = Cm(3.2); cells[2].width = Cm(5.4); cells[3].width = Cm(3.6)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("附录三：忘词时的救场句与考场提示"); B.style_run(r, 13, bold=True, color=NAVY)
    BF.hr(doc, after=4)
    BF.bullets(doc, [
        "Let me put it another way...",
        "The article says something like this...",
        "Let me give you one concrete example...",
        "If I remember correctly...",
    ], size=10.5)
    BF.bullets(doc, [
        "抽到第 N 题 → 翻到第 N 题那页，从第一句起演；这一页自身完整，不依赖其他页。",
        "两人都先背附录一的句式模板，再背每篇的三个分点；内容用中文提示词现场组织。",
        "每篇 2.3–2.9 分钟；若老师说不够 3 分钟，把下一页那一篇接上即可（题目不同也接得上，只要换开场句）。",
        "语速 125 词/分钟，每句读完停半秒；句下的“注：”行就是忘词时的中文提示。",
    ], size=10.5)

    path = os.path.join(OUT, "Oral Test 2026 - Six Topics in One Script (整合稿).docx")
    doc.save(path)
    return path

if __name__ == "__main__":
    print(build_docx())
