# -*- coding: utf-8 -*-
import sys, os, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import build_common as B
import data_flow as F
import build_flow as BF
import build_flow_html as BH
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

OUT = OUT_DIR
NAVY = RGBColor(0x14, 0x3A, 0x5E)

TITLES = {
 1: ("Unit 1", "媒介即讯息", "The Medium Is the Message"),
 2: ("Unit 2", "报纸如何维持固定的忠实读者", "Newspaper and Constant Readers"),
 3: ("Unit 4", "广播与新媒体的融合", "Radio and New Media"),
 4: ("Unit 5", "电视行业造假该怪谁", "Television Fakery and Ethics"),
 5: ("Unit 6", "什么造就一位成功的编剧", "What Makes a Successful Screenwriter"),
 6: ("SF and Technologies", "科技公司如何从科幻获得灵感", "Inspiration from Science Fiction"),
}

def keypoints(no):
    for d in B.ALL_DLG:
        if d["no"] == no:
            return d["key_points"]
    return []

def one_docx(b):
    unit, zh, en = TITLES[b["no"]]
    w = sum(len(t.split()) for _, t in b["lines"])
    doc = B.setup_doc("single")
    sec = doc.sections[0]
    B.add_header(sec, "Mass Media English  |  Oral Exam 2026  |  Topic %d" % b["no"])
    B.add_page_number_footer(sec, "口语单题稿 %d · %s" % (b["no"], zh))

    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("口语期末考试 · 单题稿 %d" % b["no"]); B.style_run(r, 16, bold=True, color=NAVY)
    p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(2)
    r = p2.add_run("%s  %s" % (unit, en)); B.style_run(r, 11.5, bold=True, color=B.BLUE)
    p3 = doc.add_paragraph(); p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.paragraph_format.space_after = Pt(8)
    r = p3.add_run("中文题目：" + zh); B.style_run(r, 10.5, color=B.GREY)
    BF.hr(doc)

    info = [
        ("原题", b["question"]),
        ("篇幅", "%d 词 ｜ %d 个回合 ｜ 预计朗读约 %.1f 分钟（老师要求 3-5 分钟时，顺着过渡句接演下一节即可）" % (w, len(b["lines"]), w / 125.0)),
        ("分工", "A 提问 / B 阐述，说到第二节互换角色"),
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
    r = p.add_run("记忆卡：只背这三行"); B.style_run(r, 13, bold=True, color=NAVY)
    BF.hr(doc, after=4)
    card = [("起头句：" + B.plain(b["lines"][0][1]), False, None),
            ("关键词：" + b["anchors"], True, B.BLUE),
            ("收尾句：" + B.plain(b["lines"][-1][1]), False, None)]
    tb = doc.add_table(rows=1, cols=1); tb.style = 'Table Grid'
    c = tb.rows[0].cells[0]; c.text = ""
    B.shade(c, 'F2F6FA')
    first = True
    for txt, bold, color in card:
        pp = c.paragraphs[0] if first else c.add_paragraph()
        first = False
        pp.paragraph_format.space_after = Pt(3); pp.paragraph_format.line_spacing = 1.3
        rr = pp.add_run(txt); B.style_run(rr, 10.5, bold=bold, color=color)
    c.width = Cm(15.6)

    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(3)
    r = p.add_run("原文要点（答题提示）"); B.style_run(r, 12, bold=True, color=NAVY)
    BF.bullets(doc, keypoints(b["no"]), size=10)

    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("对话正文 Dialogue"); B.style_run(r, 12, bold=True, color=NAVY)
    wmap = {x[0].lower(): x for x in b["words"]}
    for spk, text in b["lines"]:
        BF.line_para(doc, spk, text, wmap)

    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(3)
    r = p.add_run("本篇词汇表 Vocabulary"); B.style_run(r, 12, bold=True, color=NAVY)
    B.build_table(doc, ["Word", "音标", "中文释义"], b["words"], widths=(4.0, 3.6, 8.0))

    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(3)
    r = p.add_run("忘词时的救场句"); B.style_run(r, 12, bold=True, color=NAVY)
    BF.hr(doc, after=4)
    for x in F.RESCUE:
        pp = doc.add_paragraph(); pp.paragraph_format.space_after = Pt(2); pp.paragraph_format.left_indent = Cm(0.5)
        rr = pp.add_run(x); B.style_run(rr, 10.5, italic=True, color=RGBColor(0x44,0x44,0x44))

    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(3)
    r = p.add_run("考场提示"); B.style_run(r, 12, bold=True, color=NAVY)
    BF.hr(doc, after=4)
    BF.bullets(doc, [
        "本篇 %d 词，约 %.1f 分钟；老师说时间不够，就顺着过渡句接演下一节，合计 4-5 分钟。" % (w, w / 125.0),
        "先给关键词，再给例子；先说课文观点再展开，考官能听出你读的是课文。",
        "不要背课文原句，原文引用只保留 McLuhan 的 the medium is the message。",
        "语速按 125 词/分钟，每句读完停半秒，留出接话时间。",
    ], size=10)

    name = "口语单题稿%d_%s_%s.docx" % (b["no"], unit.replace(" ", ""), zh.replace(" ", ""))
    path = os.path.join(OUT, name)
    doc.save(path)
    return path

def one_html(b):
    unit, zh, en = TITLES[b["no"]]
    w = sum(len(t.split()) for _, t in b["lines"])
    h = []
    h.append("<h1 class='title'>口语期末考试 · 单题稿 %d</h1>" % b["no"])
    h.append("<p class='sub'>%s  %s</p>" % (html.escape(unit), html.escape(en)))
    h.append("<p class='sub' style='color:#5A5A5A;font-style:normal'>中文题目：" + html.escape(zh) + "</p>")
    h.append("<hr class='rule'>")
    info = [
        ("原题", b["question"]),
        ("篇幅", "%d 词 ｜ %d 个回合 ｜ 预计朗读约 %.1f 分钟（老师要求 3-5 分钟时，顺着过渡句接演下一节即可）" % (w, len(b["lines"]), w / 125.0)),
        ("分工", "A 提问 / B 阐述，说到第二节互换角色"),
        ("姓名/学号", "______________________________  /  ______________________________"),
    ]
    rows = "".join("<tr><td class='k'>" + html.escape(k) + "</td><td>" + html.escape(v) + "</td></tr>" for k, v in info)
    h.append("<table class='meta'>" + rows + "</table>")
    h.append("<h2 class='sec'>记忆卡：只背这三行</h2><hr class='rule'>")
    h.append("<table class='meta'><tr><td class='k'>起头句</td><td>" + html.escape(B.plain(b["lines"][0][1])) + "</td></tr>")
    h.append("<tr><td class='k'>关键词</td><td><b>" + html.escape(b["anchors"]) + "</b></td></tr>")
    h.append("<tr><td class='k'>收尾句</td><td>" + html.escape(B.plain(b["lines"][-1][1])) + "</td></tr></table>")
    h.append("<h2 class='sec'>原文要点（答题提示）</h2><hr class='rule'><ul class='b'>")
    for kp in keypoints(b["no"]):
        h.append("<li>" + html.escape(kp) + "</li>")
    h.append("</ul>")
    h.append("<h2 class='sec'>对话正文 Dialogue</h2>")
    wmap = {x[0].lower(): x for x in b["words"]}
    for spk, text in b["lines"]:
        h.append(BH.line_html(spk, text, wmap))
    h.append("<h2 class='sec'>本篇词汇表 Vocabulary</h2>")
    rows = ""
    for x, ipa, zh2 in b["words"]:
        rows += "<tr><td class='w'>" + html.escape(x) + "</td><td class='ipa'>" + html.escape(ipa) + "</td><td>" + html.escape(zh2) + "</td></tr>"
    h.append("<table class='vocab'><tr><th>Word</th><th>音标</th><th>中文释义</th></tr>" + rows + "</table>")
    h.append("<h2 class='sec'>忘词时的救场句</h2><hr class='rule'>")
    for x in F.RESCUE:
        h.append("<p class='cue'>" + html.escape(x) + "</p>")
    h.append("<h2 class='sec'>考场提示</h2><hr class='rule'><ul class='b'>")
    for x in [
        "本篇 %d 词，约 %.1f 分钟；老师说时间不够，就顺着过渡句接演下一节，合计 4-5 分钟。" % (w, w / 125.0),
        "先给关键词，再给例子；先说课文观点再展开，考官能听出你读的是课文。",
        "不要背课文原句，原文引用只保留 McLuhan 的 the medium is the message。",
        "语速按 125 词/分钟，每句读完停半秒，留出接话时间。",
    ]:
        h.append("<li>" + html.escape(x) + "</li>")
    h.append("</ul>")
    return ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>单题稿 %d</title><style>" % b["no"] +
            BH.CSS + "</style></head><body>" + "".join(h) + "</body></html>")

if __name__ == "__main__":
    for b in F.BLOCKS:
        print(one_docx(b))
        p = os.path.join(OUT, "work", "single_%d.html" % b["no"])
        open(p, "w", encoding="utf-8").write(one_html(b))
