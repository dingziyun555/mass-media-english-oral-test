# -*- coding: utf-8 -*-
import sys, os, io, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import build_common as B
import build_flow_html as BH
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

WORK = WORK_DIR
OUT = OUT_DIR
NL = chr(10)

D = json.load(io.open(os.path.join(WORK, "q3w.json"), encoding="utf-8"))
META = D["meta"]
VOCAB = D["vocab"]
A = D["answer"]

NAVY = RGBColor(0x14, 0x3A, 0x5E)
BLUE = RGBColor(0x1F, 0x63, 0xA8)
RED = RGBColor(0xA8, 0x3A, 0x2A)
GREY = RGBColor(0x5A, 0x5A, 0x5A)
TEAL = RGBColor(0x0F, 0x7B, 0x6C)
DARK = RGBColor(0x33, 0x33, 0x33)

USAGE = [
  ("dedication", "their dedication is real（他们的奉献是真实的）"),
  ("volunteer", "a volunteer teacher from a mountain village（一位山村支教志愿者）"),
  ("look up to", "that is why I look up to them（所以我敬仰他们）"),
  ("celebrities", "As for celebrities, he says the ones who raise money...（说到明星）"),
  ("salute", "the ones we should really salute（我们真正应该致敬的人）"),
  ("popular", "These three people are not popular（这三种人并不热门）"),
  ("genuine", "there are all kinds of genuine idols in America（美国有各种各样的真偶像）"),
  ("charitable", "who raise money for charitable organizations（为慈善机构募款的人）"),
]

def esc(s):
    return html.escape(s, quote=False)

def ent(tok):
    if tok in VOCAB:
        return VOCAB[tok]
    low = tok.lower()
    for k, v in VOCAB.items():
        if k.lower() == low:
            return v
    return None

def toks(s):
    return [v for k, v in B.split_marks(s) if k == "m"]

def wcount(s):
    return len(B.plain(s).split())

def hr(doc, after=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(after)
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '8')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), '143A5E')
    pbdr.append(bottom)
    pPr.append(pbdr)

def bullets(doc, items, size=10.5):
    for x in items:
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Cm(0.75)
        pf.first_line_indent = Cm(-0.45)
        pf.space_after = Pt(3)
        pf.line_spacing = 1.3
        r = p.add_run("\u2022  ")
        B.style_run(r, size, color=BLUE)
        r2 = p.add_run(x)
        B.style_run(r2, size)

def sent_para(doc, text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(0.7)
    pf.first_line_indent = Cm(-0.7)
    pf.space_after = Pt(0)
    pf.line_spacing = 1.25
    for kind, val in B.split_marks(text):
        if kind == "t":
            if val:
                r = p.add_run(val)
                B.style_run(r, 11)
        else:
            r = p.add_run(val)
            B.style_run(r, 11, bold=True)
            e = ent(val)
            if e:
                rp = p.add_run(" " + e[0])
                B.style_run(rp, 9, color=TEAL)
    return p

def zh_para(doc, zh):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(0.7)
    pf.space_after = Pt(2)
    pf.line_spacing = 1.2
    r = p.add_run("\u8bd1  ")
    B.style_run(r, 8.5, bold=True, color=RED)
    r2 = p.add_run(zh)
    B.style_run(r2, 9.5, color=DARK)

def note_para(doc, ts):
    seen = []
    for t in ts:
        e = ent(t)
        if e is None:
            continue
        if any(x[0].lower() == t.lower() for x in seen):
            continue
        seen.append((t, e))
    if not seen:
        return
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(0.7)
    pf.space_after = Pt(6)
    pf.line_spacing = 1.2
    r = p.add_run("\u6ce8  ")
    B.style_run(r, 8.5, bold=True, color=TEAL)
    for i, (w, e) in enumerate(seen):
        if i:
            rr = p.add_run("   \u00b7   ")
            B.style_run(rr, 8.5, color=RGBColor(0x9A, 0xA5, 0xB0))
        r1 = p.add_run(w)
        B.style_run(r1, 8.5, bold=True, color=DARK)
        r2 = p.add_run(" " + e[0])
        B.style_run(r2, 8.5, color=TEAL)
        r3 = p.add_run("  " + e[1])
        B.style_run(r3, 8.5, color=DARK)
    B.shade(p, 'F7F9FB')

def body_words():
    return sum(wcount(en) for p in A["paras"] for en, zh in p["sents"])

def body_sents():
    return sum(len(p["sents"]) for p in A["paras"])

def vocab_rows():
    rows = []
    seen = set()
    for p in A["paras"]:
        for en, zh in p["sents"]:
            for t in toks(en):
                e = ent(t)
                if e is None or t.lower() in seen:
                    continue
                seen.add(t.lower())
                rows.append([t, e[0], e[1]])
    return rows

def info_table(doc):
    info = [
        ("课程", META["course"]),
        ("单元", META["unit"]),
        ("课文出处", META["source"]),
        ("题目（原文）", META["question_en"]),
        ("题目（中文）", META["question_zh"]),
        ("作业形式", META["form"]),
        ("提交方式", "把「作文正文」（只有英文部分）粘进 Tronclass 的写作作业框，提交即可"),
        ("要不要录音", "不需要。这是写作作业；万一老师口头改为口头作业，用备用的 mp3 也行"),
        ("姓名 / 学号", "______________________________  /  ______________________________"),
    ]
    t = doc.add_table(rows=0, cols=2)
    t.style = 'Table Grid'
    for k, v in info:
        cells = t.add_row().cells
        cells[0].text = ""
        cells[1].text = ""
        pp = cells[0].paragraphs[0]
        pp.paragraph_format.space_after = Pt(2)
        rr = pp.add_run(k)
        B.style_run(rr, 10, bold=True, color=NAVY)
        B.shade(cells[0], 'EDF2F7')
        pp2 = cells[1].paragraphs[0]
        pp2.paragraph_format.space_after = Pt(2)
        rr2 = pp2.add_run(v)
        B.style_run(rr2, 10)
        cells[0].width = Cm(2.6)
        cells[1].width = Cm(13.0)
    return t

def build_docx():
    doc = B.setup_doc("q3w")
    sec = doc.sections[0]
    B.add_header(sec, "Mass Media English  |  Unit 5  |  Question 3  |  Written Answer")
    B.add_page_number_footer(sec, "Unit 5 第 3 题 · 书面答案")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("Unit 5 写作作业 · 第 3 题 · 个人书面答案（一人一份）")
    B.style_run(r, 16, bold=True, color=NAVY)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(2)
    r = p2.add_run(META["question_en"])
    B.style_run(r, 10.5, italic=True, color=GREY)
    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.paragraph_format.space_after = Pt(8)
    r = p3.add_run(META["source"])
    B.style_run(r, 10, color=GREY)
    hr(doc)
    info_table(doc)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run("这份作业怎么写才对（得分点）")
    B.style_run(r, 13, bold=True, color=RED)
    bullets(doc, [
        "直接回答题目：Yes, I do have my own idols，并描述三个人（医生 / 快递员 / 支教老师）。",
        "先引课文：作者 Bob Batz 反对 American Idol 的大吹大擂，真正的偶像是 ordinary people，说明你是读了课文才想到这一点的。",
        "教材要求：本题对应 Unit 5 Vocabulary Activity —— 至少 6 句话，并尽量用上给定的 8 个目标词（dedication / volunteer / look up to / celebrities / salute / popular / genuine / charitable）。本文共 %d 句，8 个目标词全部用上了。" % body_sents(),
        "每个例子要有一句具体细节（八点前到诊所 / 暴雨送顶楼 / 自己付房租），不要只说他很好。",
        "句子简单、词汇基础（3000–4000 频次段），不写长难句；老师看的是有没有答到点上。",
        "全文约 %d 词，交的长度刚好，不多不少。" % body_words(),
    ])
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run("结构骨架（照着这个顺序写，三段十二句）")
    B.style_run(r, 12.5, bold=True, color=NAVY)
    hr(doc, after=4)
    tb = doc.add_table(rows=1, cols=2)
    tb.style = 'Table Grid'
    hdr = tb.rows[0].cells
    for i, h in enumerate(["段落", "这一段写什么"]):
        hdr[i].text = ""
        pp = hdr[i].paragraphs[0]
        pp.paragraph_format.space_after = Pt(2)
        rr = pp.add_run(h)
        B.style_run(rr, 9.5, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
        B.shade(hdr[i], '143A5E')
    for p2 in A["paras"]:
        cells = tb.add_row().cells
        for j, v in enumerate([p2["title"].split(" ")[0], p2["title"].split(" ", 1)[1]]):
            cells[j].text = ""
            pp = cells[j].paragraphs[0]
            pp.paragraph_format.space_after = Pt(2)
            pp.paragraph_format.line_spacing = 1.25
            rr = pp.add_run(v)
            B.style_run(rr, 9.5, bold=(j == 0), color=(NAVY if j == 0 else None))
        cells[0].width = Cm(1.2)
        cells[1].width = Cm(14.4)

    doc.add_page_break()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(A["title_en"])
    B.style_run(r, 15, bold=True, color=NAVY)
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(6)
    r = p2.add_run(A["title_zh"])
    B.style_run(r, 10.5, color=GREY)
    hr(doc, after=6)
    for para in A["paras"]:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(para["title"])
        B.style_run(r, 11.5, bold=True, color=NAVY)
        ts = []
        for en, zh in para["sents"]:
            sent_para(doc, en)
            zh_para(doc, zh)
            ts.extend(toks(en))
        note_para(doc, ts)
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    r = p.add_run("全文约 %d 词 ／ 共 %d 句（要求至少 6 句）" % (body_words(), body_sents()))
    B.style_run(r, 9.5, italic=True, color=GREY)

    doc.add_page_break()
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("附一：教材指定的 8 个目标词（本文全部用上）")
    B.style_run(r, 13, bold=True, color=NAVY)
    hr(doc, after=5)
    rows = []
    for w, use in USAGE:
        e = ent(w)
        if e:
            rows.append([w, e[0], e[1], use])
    B.build_table(doc, ["目标词", "音标", "中文释义", "在本文中的用法"], rows, widths=(3.0, 2.8, 3.6, 6.6))
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("附二：本文全部重点词（带国际音标）")
    B.style_run(r, 13, bold=True, color=NAVY)
    hr(doc, after=5)
    B.build_table(doc, ["Word", "音标", "中文释义"], vocab_rows(), widths=(4.0, 3.6, 8.0))
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("附三：提交清单")
    B.style_run(r, 13, bold=True, color=NAVY)
    hr(doc, after=4)
    bullets(doc, [
        "① 英文正文只有上面「作文正文」那三段（含标题 My Own Idols），中间的「译」和「注」不要粘进作业框。",
        "② 纯文本版：Assignment-2-Unit5-Q3-Written-Answer.txt，可直接全选复制粘贴。",
        "③ 不用上传录音：老师截图上写的是「写作作业」。万一改成口头提交，用 Assignment-2-Unit5-Q3-StudentA.mp3 备用。",
        "④ 交之前检查三件事：有 8 个目标词、至少 6 句、每段都有具体例子。",
    ])
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    r = p.add_run("课文出处：Mass Media English, Unit 5 Television, Passage B \u201cI've Got Your American Idols Right Here\u201d (Bob Batz), textbook pp.74-75。Vocabulary Activity 要求见 textbook p.76。")
    B.style_run(r, 9.5, italic=True, color=GREY)

    path = os.path.join(OUT, "Assignment 2 - Question 3 - Written Answer (书面写作版·一人一份).docx")
    doc.save(path)
    return path

CSS = BH.CSS + """
p.en { margin:0 0 0 0; padding-left:1.5em; text-indent:-1.5em; font-size:11pt; line-height:1.28; }
p.en b { color:#143A5E; }
p.en span.ipa { color:#0F7B6C; font-size:9pt; }
p.zh { margin:0 0 1px 0; padding-left:1.9em; font-size:9.5pt; line-height:1.3; color:#333; }
p.zh b { color:#A83A2A; }
p.note { margin:0 0 6px 0; padding:3px 7px; background:#F7F9FB; font-size:8.8pt; color:#333; line-height:1.3; }
p.note b { color:#0F7B6C; }
p.note span.w { color:#222; font-weight:bold; }
p.shead { font-size:11.5pt; font-weight:bold; color:#143A5E; margin:7px 0 2px 0; }
table.kw { width:100%; border-collapse:collapse; margin:3px 0 6px 0; }
table.kw th { background:#143A5E; color:#fff; font-size:10pt; border:1px solid #9FB3C8; padding:3px 6px; text-align:left; }
table.kw td { border:1px solid #C9D4DF; font-size:10pt; padding:2px 6px; vertical-align:top; }
td.w { font-weight:bold; }
td.ipa { color:#0F7B6C; }
"""

def en_html(text):
    out = []
    for kind, val in B.split_marks(text):
        if kind == "t":
            out.append(esc(val))
        else:
            out.append("<b>" + esc(val) + "</b>")
            e = ent(val)
            if e:
                out.append('<span class="ipa"> ' + esc(e[0]) + "</span>")
    return "".join(out)

def note_html(ts):
    seen = []
    for t in ts:
        e = ent(t)
        if e is None:
            continue
        if any(x[0].lower() == t.lower() for x in seen):
            continue
        seen.append((t, e))
    if not seen:
        return ""
    parts = []
    for w, e in seen:
        parts.append('<span class="w">' + esc(w) + "</span> " + esc(e[0]) + "  " + esc(e[1]))
    return '<p class="note"><b>注</b>  ' + "   \u00b7   ".join(parts) + "</p>"

def build_html():
    b = []
    b.append("<h1 class='title'>Unit 5 写作作业 · 第 3 题 · 个人书面答案（一人一份）</h1>")
    b.append("<p class='sub'>" + esc(META["question_en"]) + "</p>")
    b.append("<p class='sub2'>" + esc(META["source"]) + "</p><hr class='rule'>")
    info = [
        ("课程", META["course"]),
        ("单元", META["unit"]),
        ("课文出处", META["source"]),
        ("题目（原文）", META["question_en"]),
        ("题目（中文）", META["question_zh"]),
        ("作业形式", META["form"]),
        ("提交方式", "把「作文正文」（只有英文部分）粘进 Tronclass 的写作作业框，提交即可"),
        ("要不要录音", "不需要。这是写作作业；万一老师口头改为口头作业，用备用的 mp3 也行"),
        ("姓名/学号", "______________________________  /  ______________________________"),
    ]
    rows = "".join("<tr><td class='k'>" + esc(k) + "</td><td>" + esc(v) + "</td></tr>" for k, v in info)
    b.append("<table class='meta'>" + rows + "</table>")
    b.append("<h2 class='sec' style='color:#A83A2A'>这份作业怎么写才对（得分点）</h2><ul class='b'>")
    for x in [
      "直接回答题目：Yes, I do have my own idols，并描述三个人（医生 / 快递员 / 支教老师）。",
      "先引课文：作者 Bob Batz 反对 American Idol 的大吹大擂，真正的偶像是 ordinary people，说明你是读了课文才想到这一点的。",
      "教材要求：本题对应 Unit 5 Vocabulary Activity —— 至少 6 句话，并尽量用上给定的 8 个目标词（dedication / volunteer / look up to / celebrities / salute / popular / genuine / charitable）。本文共 %d 句，8 个目标词全部用上了。" % body_sents(),
      "每个例子要有一句具体细节（八点前到诊所 / 暴雨送顶楼 / 自己付房租），不要只说“他很好”。",
      "句子简单、词汇基础（3000–4000 频次段），不写长难句；老师看的是有没有答到点上。",
      "全文约 %d 词，交的长度刚好，不多不少。" % body_words(),
    ]:
        b.append("<li>" + esc(x) + "</li>")
    b.append("</ul>")
    b.append("<h2 class='sec'>结构骨架（照着这个顺序写，三段十二句）</h2><hr class='rule'>")
    rws = ""
    for para in A["paras"]:
        rws += "<tr><td><b>" + esc(para["title"].split(" ")[0]) + "</b></td><td>" + esc(para["title"].split(" ", 1)[1]) + "</td></tr>"
    b.append("<table class='meta'><tr><td class='k'>段落</td><td>这一段写什么</td></tr>" + rws + "</table>")
    b.append("<div class='pagebreak'></div>")
    b.append("<h1 class='title'>" + esc(A["title_en"]) + "</h1>")
    b.append("<p class='sub'>" + esc(A["title_zh"]) + "</p><hr class='rule'>")
    for para in A["paras"]:
        b.append("<p class='shead'>" + esc(para["title"]) + "</p>")
        ts = []
        for en, zh in para["sents"]:
            b.append("<p class='en'>" + en_html(en) + "</p>")
            b.append("<p class='zh'><b>译</b>　" + esc(zh) + "</p>")
            ts.extend(toks(en))
        b.append(note_html(ts))
    b.append("<p class='meta-line'>全文约 %d 词 ／ 共 %d 句（要求至少 6 句）</p>" % (body_words(), body_sents()))
    b.append("<div class='pagebreak'></div>")
    b.append("<h2 class='sec'>附一：教材指定的 8 个目标词（本文全部用上）</h2><hr class='rule'>")
    rws = ""
    for w2, use in USAGE:
        e = ent(w2)
        if e:
            rws += "<tr><td class='w'>" + esc(w2) + "</td><td class='ipa'>" + esc(e[0]) + "</td><td>" + esc(e[1]) + "</td><td>" + esc(use) + "</td></tr>"
    b.append("<table class='kw'><tr><th>目标词</th><th>音标</th><th>中文释义</th><th>在本文中的用法</th></tr>" + rws + "</table>")
    b.append("<h2 class='sec'>附二：本文全部重点词（带国际音标）</h2><hr class='rule'>")
    rws = ""
    for w3, ipa, zh3 in vocab_rows():
        rws += "<tr><td class='w'>" + esc(w3) + "</td><td class='ipa'>" + esc(ipa) + "</td><td>" + esc(zh3) + "</td></tr>"
    b.append("<table class='kw'><tr><th>Word</th><th>音标</th><th>中文释义</th></tr>" + rws + "</table>")
    b.append("<h2 class='sec'>附三：提交清单</h2><hr class='rule'><ul class='b'>")
    for x in [
      "① 英文正文只有上面「作文正文」那三段（含标题 My Own Idols），中间的「译」和「注」不要粘进作业框。",
      "② 纯文本版：Assignment-2-Unit5-Q3-Written-Answer.txt，可直接全选复制粘贴。",
      "③ 不用上传录音：老师截图上写的是「写作作业」。万一改成口头提交，用 Assignment-2-Unit5-Q3-StudentA.mp3 备用。",
      "④ 交之前检查三件事：有 8 个目标词、至少 6 句、每段都有具体例子。",
    ]:
        b.append("<li>" + esc(x) + "</li>")
    b.append("</ul>")
    b.append("<p class='meta-line'>课文出处：Mass Media English, Unit 5 Television, Passage B \u201cI've Got Your American Idols Right Here\u201d (Bob Batz), textbook pp.74-75。Vocabulary Activity 要求见 textbook p.76。</p>")
    return ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>Unit 5 Q3 书面答案</title><style>" + CSS +
            "</style></head><body>" + "".join(b) + "</body></html>")

if __name__ == "__main__":
    print(build_docx())
    hp = os.path.join(WORK, "q3w.html")
    io.open(hp, "w", encoding="utf-8").write(build_html())
    print(hp)
    print("words", body_words(), "sentences", body_sents())
