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

D = json.load(io.open(os.path.join(WORK, "q3.json"), encoding="utf-8"))
META = D["meta"]
VOCAB = D["vocab"]
SCRIPTS = D["scripts"]
AUDIO = {"A": 193.14, "B": 244.48}

NAVY = RGBColor(0x14, 0x3A, 0x5E)
BLUE = RGBColor(0x1F, 0x63, 0xA8)
RED = RGBColor(0xA8, 0x3A, 0x2A)
GREY = RGBColor(0x5A, 0x5A, 0x5A)
TEAL = RGBColor(0x0F, 0x7B, 0x6C)
DARK = RGBColor(0x33, 0x33, 0x33)

def esc(s):
    return html.escape(s, quote=False)

def plain(s):
    return B.plain(s)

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
    return len(plain(s).split())

def mmss(s):
    t = int(round(s * 60.0))
    return "%02d:%02d" % (t // 60, t % 60)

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
    pf.space_after = Pt(1)
    pf.line_spacing = 1.35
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
    pf.space_after = Pt(3)
    pf.line_spacing = 1.25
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
    pf.space_after = Pt(9)
    pf.line_spacing = 1.25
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

def vocab_rows(key):
    rows = []
    seen = set()
    for p in SCRIPTS[key]["paras"]:
        for en, zh in p["sents"]:
            for t in toks(en):
                e = ent(t)
                if e is None or t.lower() in seen:
                    continue
                seen.add(t.lower())
                rows.append([t, e[0], e[1]])
    return rows

def dur_str(sec):
    t = int(round(sec))
    return "%d 分 %02d 秒" % (t // 60, t % 60)

def script_rows(key):
    out = []
    paras = SCRIPTS[key]["paras"]
    tot_w = sum(sum(wcount(en) for en, zh in p["sents"]) for p in paras)
    total_sec = AUDIO[key]
    t0 = 0.0
    for p in paras:
        w = sum(wcount(en) for en, zh in p["sents"])
        step = (w / float(tot_w)) * total_sec
        a, b = mmss(t0), mmss(t0 + step)
        out.append((p["title"], a, b, w, p["sents"]))
        t0 += step
    return out, total_sec / 60.0

def info_table(doc):
    info = [
        ("课程", META["course"]),
        ("单元", META["unit"]),
        ("课文出处", META["source"]),
        ("题目（原文）", META["question_en"]),
        ("题目（中文）", META["question_zh"]),
        ("作业形式", "个人作业 —— 两位同学各交一份，所以下面给两份内容不同的稿子"),
        ("提交方式", "把对应版本的英文正文粘进作业框（或上传 docx/PDF），再上传对应的录音文件"),
        ("录音文件", "Assignment-2-Unit5-Q3-StudentA.mp3（甲·沉稳男声）／Assignment-2-Unit5-Q3-StudentB.mp3（乙·优雅女声）"),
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
    doc = B.setup_doc("q3")
    sec = doc.sections[0]
    B.add_header(sec, "Mass Media English  |  Unit 5  |  Question 3  |  Individual Oral Scripts")
    B.add_page_number_footer(sec, "Unit 5 第 3 题 · 个人口语稿")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("Unit 5 书面作业 · 第 3 题 · 个人口语稿（两人各一份）")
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
    r = p.add_run("重要提醒")
    B.style_run(r, 13, bold=True, color=RED)
    bullets(doc, [
        "这是个人作业：两位同学各交一份，文本必须不同。甲交第一份、乙交第二份，不要互换。",
        "两份都是一个人的讲述（不是对话），一个人从头讲到尾，时长都在老师要求之内。",
        "每段前面标了时间点，已经和录音逐段对齐，直接跟着录音念最省力；每句读完停半秒。",
        "英文里加粗的词后面跟的是国际音标；每句英文下面的“译”是中文意思，念的时候不要念出来。",
        "课文得分点照原文念：American Idol、hoopla、paramedic、EMT、genuine idols、look up to。",
    ])
    for key in ("A", "B"):
        sc = SCRIPTS[key]
        rows, total = script_rows(key)
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run("记忆骨架 · " + sc["label"])
        B.style_run(r, 12.5, bold=True, color=NAVY)
        hr(doc, after=4)
        tb = doc.add_table(rows=1, cols=2)
        tb.style = 'Table Grid'
        hdr = tb.rows[0].cells
        for i, h in enumerate(["顺序", "照着背下来的内容"]):
            hdr[i].text = ""
            pp = hdr[i].paragraphs[0]
            pp.paragraph_format.space_after = Pt(2)
            rr = pp.add_run(h)
            B.style_run(rr, 9.5, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
            B.shade(hdr[i], '143A5E')
        for i, x in enumerate(sc["skeleton"]):
            cells = tb.add_row().cells
            for j, v in enumerate([str(i + 1), x]):
                cells[j].text = ""
                pp = cells[j].paragraphs[0]
                pp.paragraph_format.space_after = Pt(2)
                pp.paragraph_format.line_spacing = 1.25
                rr = pp.add_run(v)
                B.style_run(r, 9.5, bold=(j == 0), color=(NAVY if j == 0 else None))
            cells[0].width = Cm(1.2)
            cells[1].width = Cm(14.4)
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(3)
        r = p.add_run("合计约 %d 词 ｜ 录音时长 %s ｜ 时间点与录音一一对应" % (sum(x[3] for x in rows), dur_str(total * 60)))
        B.style_run(r, 9.5, italic=True, color=GREY)

    for key in ("A", "B"):
        sc = SCRIPTS[key]
        rows, total = script_rows(key)
        doc.add_page_break()
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(sc["label"])
        B.style_run(r, 13, bold=True, color=NAVY)
        p2 = doc.add_paragraph()
        p2.paragraph_format.space_after = Pt(4)
        r = p2.add_run("录音声线：" + sc["voice"] + "　｜　" + sc["note"])
        B.style_run(r, 10, color=GREY)
        hr(doc, after=6)
        for title, a, b, w, sents in rows:
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(3)
            r = p.add_run("[%s-%s]  " % (a, b))
            B.style_run(r, 9.5, bold=True, color=BLUE)
            r2 = p.add_run(title)
            B.style_run(r2, 11.5, bold=True, color=NAVY)
            ts = []
            for en, zh in sents:
                sent_para(doc, en)
                zh_para(doc, zh)
                ts.extend(toks(en))
            note_para(doc, ts)
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        r = p.add_run("本篇合计约 %d 词 ｜ 录音时长 %s ｜ 时间点与录音一一对应" % (sum(x[3] for x in rows), dur_str(total * 60)))
        B.style_run(r, 9.5, italic=True, color=GREY)
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run("本篇词汇表 Vocabulary（带国际音标）")
        B.style_run(r, 11.5, bold=True, color=NAVY)
        B.build_table(doc, ["Word", "音标", "中文释义"], vocab_rows(key), widths=(4.0, 3.6, 8.0))

    doc.add_page_break()
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("附：课文核心词汇总表")
    B.style_run(r, 13, bold=True, color=NAVY)
    hr(doc, after=5)
    core = ["hoopla", "genuine", "look up to", "ordinary", "idols", "paramedic", "EMT", "foster parents",
            "inner-city", "shelter", "volunteer", "mail carrier", "crossing guard", "celebrity", "charity",
            "missionary", "cop", "beat", "salute", "dedication", "worship", "humble", "perseverance", "role model"]
    rows = []
    for w in core:
        e = ent(w)
        if e:
            rows.append([w, e[0], e[1]])
    B.build_table(doc, ["Word", "音标", "中文释义"], rows, widths=(4.0, 3.6, 8.0))
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run("提交清单")
    B.style_run(r, 12.5, bold=True, color=NAVY)
    hr(doc, after=4)
    bullets(doc, [
        "① 本 docx / PDF（打印版带页码）：自己留一份，上传作业系统。",
        "② 纯文本 .txt：Assignment-2-Unit5-Q3-StudentA.txt（甲）或 Assignment-2-Unit5-Q3-StudentB.txt（乙），直接粘进作业框。",
        "③ 录音 mp3：Assignment-2-Unit5-Q3-StudentA.mp3 或 Assignment-2-Unit5-Q3-StudentB.mp3。",
        "④ 背诵版 .txt：Assignment-2-Unit5-Q3-两份带中文释义(背诵版).txt，忘词时先看“译”那一行。",
    ])
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    r = p.add_run("课文出处：Mass Media English, Unit 5 Television, Passage B \u201cI've Got Your American Idols Right Here\u201d (Bob Batz), textbook pp.74-75。文中引用的原句为课文金句，其余例子为个人经历。")
    B.style_run(r, 9.5, italic=True, color=GREY)

    path = os.path.join(OUT, "Assignment 2 - Question 3 - Individual Oral Scripts 两人各一份 (个人口语稿).docx")
    doc.save(path)
    return path

CSS = BH.CSS + """
p.en { margin:0 0 1px 0; padding-left:1.5em; text-indent:-1.5em; font-size:11pt; line-height:1.45; }
p.en b { color:#143A5E; }
p.en span.ipa { color:#0F7B6C; font-size:9pt; }
p.zh { margin:0 0 2px 0; padding-left:1.9em; font-size:9.5pt; color:#333; }
p.zh b { color:#A83A2A; }
p.note { margin:0 0 10px 0; padding:3px 7px; background:#F7F9FB; font-size:8.8pt; color:#333; line-height:1.45; }
p.note b { color:#0F7B6C; }
p.note span.w { color:#222; font-weight:bold; }
p.shead { font-size:11.5pt; font-weight:bold; color:#143A5E; margin:10px 0 3px 0; }
p.tp { font-size:10pt; font-weight:bold; color:#1F63A8; margin:8px 0 2px 0; }
table.skel { width:100%; border-collapse:collapse; margin:3px 0 6px 0; }
table.skel th { background:#143A5E; color:#fff; font-size:9.5pt; border:1px solid #9FB3C8; padding:3px 5px; text-align:left; }
table.skel td { border:1px solid #C9D4DF; font-size:9.5pt; padding:2px 5px; vertical-align:top; }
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
    b.append("<h1 class='title'>Unit 5 书面作业 · 第 3 题 · 个人口语稿（两人各一份）</h1>")
    b.append("<p class='sub'>" + esc(META["question_en"]) + "</p>")
    b.append("<p class='sub2'>" + esc(META["source"]) + "</p><hr class='rule'>")
    info = [
        ("课程", META["course"]),
        ("单元", META["unit"]),
        ("课文出处", META["source"]),
        ("题目（原文）", META["question_en"]),
        ("题目（中文）", META["question_zh"]),
        ("作业形式", "个人作业 —— 两位同学各交一份，所以下面给两份内容不同的稿子"),
        ("提交方式", "把对应版本的英文正文粘进作业框（或上传 docx/PDF），再上传对应的录音文件"),
        ("录音文件", "Assignment-2-Unit5-Q3-StudentA.mp3（甲·沉稳男声）／Assignment-2-Unit5-Q3-StudentB.mp3（乙·优雅女声）"),
        ("姓名/学号", "______________________________  /  ______________________________"),
    ]
    rows = "".join("<tr><td class='k'>" + esc(k) + "</td><td>" + esc(v) + "</td></tr>" for k, v in info)
    b.append("<table class='meta'>" + rows + "</table>")
    b.append("<h2 class='sec' style='color:#A83A2A'>重要提醒</h2><ul class='b'>")
    for x in [
      "这是个人作业：两位同学各交一份，文本必须不同。甲交第一份、乙交第二份，不要互换。",
      "两份都是一个人的讲述（不是对话），一个人从头讲到尾，时长都在老师要求之内。",
      "每段前面标了时间点，已经和录音逐段对齐，直接跟着录音念最省力；每句读完停半秒。",
      "英文里加粗的词后面跟的是国际音标；每句英文下面的“译”是中文意思，念的时候不要念出来。",
      "课文得分点照原文念：American Idol、hoopla、paramedic、EMT、genuine idols、look up to。",
    ]:
        b.append("<li>" + esc(x) + "</li>")
    b.append("</ul>")
    for key in ("A", "B"):
        sc = SCRIPTS[key]
        rows, total = script_rows(key)
        b.append("<h2 class='sec'>记忆骨架 · " + esc(sc["label"]) + "</h2><hr class='rule'>")
        rws = ""
        for i, x in enumerate(sc["skeleton"]):
            rws += "<tr><td><b>" + str(i + 1) + "</b></td><td>" + esc(x) + "</td></tr>"
        b.append("<table class='skel'><tr><th>顺序</th><th>照着背下来的内容</th></tr>" + rws + "</table>")
        b.append("<p class='meta-line'>合计约 %d 词 ｜ 录音时长 %s ｜ 时间点与录音一一对应</p>" % (sum(x[3] for x in rows), dur_str(total * 60)))

    for key in ("A", "B"):
        sc = SCRIPTS[key]
        rows, total = script_rows(key)
        b.append("<div class='pagebreak'></div>")
        b.append("<h2 class='sec'>" + esc(sc["label"]) + "</h2>")
        b.append("<p class='sub2'>录音声线：" + esc(sc["voice"]) + "　｜　" + esc(sc["note"]) + "</p><hr class='rule'>")
        for title, a, bb, w, sents in rows:
            b.append("<p class='tp'>[" + a + "-" + bb + "]　" + esc(title) + "</p>")
            ts = []
            for en, zh in sents:
                b.append("<p class='en'>" + en_html(en) + "</p>")
                b.append("<p class='zh'><b>译</b>　" + esc(zh) + "</p>")
                ts.extend(toks(en))
            b.append(note_html(ts))
        b.append("<p class='meta-line'>本篇合计约 %d 词 ｜ 录音时长 %s ｜ 时间点与录音一一对应</p>" % (sum(x[3] for x in rows), dur_str(total * 60)))
        b.append("<h3 class='sec'>本篇词汇表 Vocabulary（带国际音标）</h3>")
        rws = ""
        for w2, ipa, zh2 in vocab_rows(key):
            rws += "<tr><td class='w'>" + esc(w2) + "</td><td class='ipa'>" + esc(ipa) + "</td><td>" + esc(zh2) + "</td></tr>"
        b.append("<table class='kw'><tr><th>Word</th><th>音标</th><th>中文释义</th></tr>" + rws + "</table>")

    b.append("<div class='pagebreak'></div>")
    b.append("<h2 class='sec'>附：课文核心词汇总表</h2><hr class='rule'>")
    core = ["hoopla", "genuine", "look up to", "ordinary", "idols", "paramedic", "EMT", "foster parents",
            "inner-city", "shelter", "volunteer", "mail carrier", "crossing guard", "celebrity", "charity",
            "missionary", "cop", "beat", "salute", "dedication", "worship", "humble", "perseverance", "role model"]
    rws = ""
    for w3 in core:
        e = ent(w3)
        if e:
            rws += "<tr><td class='w'>" + esc(w3) + "</td><td class='ipa'>" + esc(e[0]) + "</td><td>" + esc(e[1]) + "</td></tr>"
    b.append("<table class='kw'><tr><th>Word</th><th>音标</th><th>中文释义</th></tr>" + rws + "</table>")
    b.append("<h2 class='sec'>提交清单</h2><hr class='rule'><ul class='b'>")
    for x in [
      "① 本 docx / PDF（打印版带页码）：自己留一份，上传作业系统。",
      "② 纯文本 .txt：Assignment-2-Unit5-Q3-StudentA.txt（甲）或 Assignment-2-Unit5-Q3-StudentB.txt（乙），直接粘进作业框。",
      "③ 录音 mp3：Assignment-2-Unit5-Q3-StudentA.mp3 或 Assignment-2-Unit5-Q3-StudentB.mp3。",
      "④ 背诵版 .txt：Assignment-2-Unit5-Q3-两份带中文释义(背诵版).txt，忘词时先看“译”那一行。",
    ]:
        b.append("<li>" + esc(x) + "</li>")
    b.append("</ul>")
    b.append("<p class='meta-line'>课文出处：Mass Media English, Unit 5 Television, Passage B \u201cI've Got Your American Idols Right Here\u201d (Bob Batz), textbook pp.74-75。文中引用的原句为课文金句，其余例子为个人经历。</p>")
    return ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>Unit 5 Q3 个人口语稿</title><style>" + CSS +
            "</style></head><body>" + "".join(b) + "</body></html>")

if __name__ == "__main__":
    print(build_docx())
    hp = os.path.join(WORK, "q3.html")
    io.open(hp, "w", encoding="utf-8").write(build_html())
    print(hp)
    for key in ("A", "B"):
        rows, total = script_rows(key)
        print(key, sum(x[3] for x in rows), "words", round(total, 2), "min")
