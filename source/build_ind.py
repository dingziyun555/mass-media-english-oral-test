# -*- coding: utf-8 -*-
import sys, os, io, html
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
NAVY = RGBColor(0x14, 0x3A, 0x5E)
CSS = BH.CSS + """
p.t { margin:0 0 6px 0; text-indent:2.2em; text-indent:-2.2em; }
p.t span.tm { color:#1F63A8; font-weight:bold; font-size:9pt; }
table.kw { width:100%; border-collapse:collapse; margin:4px 0 8px 0; }
table.kw th { background:#143A5E; color:#fff; font-size:10pt; border:1px solid #9FB3C8; padding:3px 6px; text-align:left; }
table.kw td { border:1px solid #C9D4DF; font-size:10pt; padding:2px 6px; vertical-align:top; }
td.w { font-weight:bold; }
td.ipa { color:#0F7B6C; }
"""

def load(fn):
    t = io.open(os.path.join(WORK, fn), encoding="utf-8").read()
    lines = [l.rstrip() for l in t.split(chr(10)) if l.strip()]
    return lines

def mmss(s):
    return "%02d:%02d" % (int(s) // 60, int(s) % 60)

def esc(s):
    return html.escape(s, quote=False)

VERSIONS = [
    {"fn": "voice_v1.txt", "who": "版本一 · 学生甲（建议由男生提交）", "voice": "沉稳男声 English_Trustworthy_Man",
     "mp3": "Assignment-1-Odyssey-of-a-New-Writer-Version1-Full.mp3", "min": "5 分 27 秒",
     "note": "按时间顺序讲：公园长椅 → 做计划 → 打基础 → 调研 → 查询信与经纪人名录 → development 与结果，最后给五点心得。"},
    {"fn": "voice_v2b.txt", "who": "版本二 · 学生乙（建议由女生提交）", "voice": "优雅女声 English_Graceful_Lady",
     "mp3": "Assignment-1-Odyssey-of-a-New-Writer-Version2-StudentB.mp3", "min": "6 分 20 秒",
     "note": "倒着讲：先讲一百万美元的结果，再回到公园长椅；同样的六步，但句子、开头和结尾都不一样。"},
]

KEYWORDS = [
    ["plan", "/plæn/", "n. 计划；规划"],
    ["park bench", "/ˌpɑːk ˈbentʃ/", "n. 公园长椅"],
    ["screenplay", "/ˈskriːnpleɪ/", "n. 电影剧本"],
    ["genre", "/ˈʒɒnrə/", "n. 体裁；类型"],
    ["hatch", "/hætʃ/", "v. 构思（情节）"],
    ["catch-22", "/ˌkætʃ twentiː ˈtuː/", "n. 难以摆脱的困境"],
    ["query letter", "/ˈkwiəri ˌletə(r)/", "n. 查询信；约稿自荐信"],
    ["agent", "/ˈeɪdʒənt/", "n. 经纪人；稿件代理人"],
    ["development", "/dɪˈveləpmənt/", "n. （影视公司）开发部"],
    ["option", "/ˈɒpʃn/", "v. （影视业）取得拍摄权"],
    ["producer", "/prəˈdjuːsə(r)/", "n. 制片人"],
    ["stockpile", "/ˈstɒkpaɪl/", "v. 大量储备"],
    ["luck", "/lʌk/", "n. 运气"],
]

def blocks():
    out = []
    for v in VERSIONS:
        lines = load(v["fn"])
        words = sum(len(l.split()) for l in lines)
        t0 = 0.0
        segs = []
        for ln in lines:
            seg = len(ln.split()) / 130.0
            segs.append((mmss(t0), mmss(t0 + seg), ln))
            t0 += seg
        out.append((v, lines, words, segs))
    return out

def docx():
    doc = B.setup_doc("ind")
    sec = doc.sections[0]
    B.add_header(sec, "Mass Media English  |  Optional-Oral Practice  |  Individual Oral Scripts")
    B.add_page_number_footer(sec, "个人口语稿 · 两人各一份")
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("Optional-Oral Practice · 个人口语稿（两人各一份）"); B.style_run(r, 16, bold=True, color=NAVY)
    p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(2)
    r = p2.add_run("According to the essay - Odyssey of a New Writer, how did the writer find her agents? (retell the process)")
    B.style_run(r, 10.5, italic=True, color=B.GREY)
    p3 = doc.add_paragraph(); p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.paragraph_format.space_after = Pt(8)
    r = p3.add_run("Mass Media English · Unit 6 Film · textbook pp.91-93"); B.style_run(r, 10, color=B.GREY)
    hr = doc.add_paragraph()
    pPr = hr._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr'); bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), '8'); bottom.set(qn('w:space'), '1'); bottom.set(qn('w:color'), '143A5E')
    pbdr.append(bottom); pPr.append(pbdr)

    info = [
        ("作业名称", "Optional-Oral Practice（个人作业，不计入总成绩）"),
        ("作业形式", "个人作业 —— 两位同学各交一份，所以本文档给两份内容不同的稿子"),
        ("题目", "According to the essay - Odyssey of a New Writer, how did the writer find her agents? (retell the process)"),
        ("提交方式", "把对应版本的英文正文粘进作业框（或上传 docx/PDF），再上传对应的录音文件"),
        ("录音文件", "Version1-Full.mp3（沉稳男声 5 分 27 秒）／Version2-StudentB.mp3（优雅女声 6 分 20 秒）"),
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
    r = p.add_run("重要提醒"); B.style_run(r, 13, bold=True, color=RGBColor(0xA8,0x3A,0x2A))
    for x in [
      "这是个人作业：两位同学各交一份，文本必须不同。下面两份稿子讲的六个步骤完全一样，但开头、句子和结尾都不一样，甲交第一份、乙交第二份，不要互换。",
      "两份都是一个人的讲述（不是对话），一个人从头讲到底，时长都在老师要求之内。",
      "每段前面标了时间点，可对着录音练习；念的时候每句停半秒，控制在 130 词/分钟左右。",
      "专有名词照课文念：The Writer's Market、Writers Guild、development、Bats、Tri Star、one million dollars —— 这些是得分点。",
    ]:
        pp = doc.add_paragraph()
        pf = pp.paragraph_format
        pf.left_indent = Cm(0.75); pf.first_line_indent = Cm(-0.45); pf.space_after = Pt(3); pf.line_spacing = 1.3
        rr = pp.add_run("•  "); B.style_run(rr, 10.5, color=RGBColor(0x1F,0x63,0xA8))
        rr2 = pp.add_run(x); B.style_run(rr2, 10.5)

    for v, lines, words, segs in blocks():
        doc.add_page_break()
        p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
        r = p.add_run(v["who"]); B.style_run(r, 13, bold=True, color=NAVY)
        p2 = doc.add_paragraph(); p2.paragraph_format.space_after = Pt(4)
        r = p2.add_run("录音声线：" + v["voice"] + "　｜　录音时长：" + v["min"] + "　｜　" + v["note"])
        B.style_run(r, 10, color=B.GREY)
        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(4)
        r = p.add_run("逐段文案（带时间点，按 130 词/分钟估算）"); B.style_run(r, 11.5, bold=True, color=B.BLUE)
        for a, b, ln in segs:
            pp = doc.add_paragraph()
            pf = pp.paragraph_format
            pf.left_indent = Cm(2.3); pf.first_line_indent = Cm(-2.3); pf.space_after = Pt(6); pf.line_spacing = 1.4
            rt = pp.add_run("[%s-%s]  " % (a, b)); B.style_run(rt, 9, bold=True, color=RGBColor(0x1F,0x63,0xA8))
            rr = pp.add_run(ln); B.style_run(rr, 11)
        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6)
        r = p.add_run("合计约 %d 词 ｜ 朗读约 %.1f 分钟（时间点仅供练习参考）" % (words, words / 130.0))
        B.style_run(r, 9.5, italic=True, color=B.GREY)

    doc.add_page_break()
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("附：核心词汇表（两份稿子通用）"); B.style_run(r, 13, bold=True, color=NAVY)
    B.build_table(doc, ["Word", "音标", "中文释义"], KEYWORDS, widths=(4.0, 3.6, 8.0))
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6)
    r = p.add_run("课文出处：Mass Media English, Unit 6 Film, “Odyssey of a New Writer”, textbook pp.91-93。文中引用的六个步骤与结尾金句均来自该课文。")
    B.style_run(r, 9.5, italic=True, color=B.GREY)

    path = os.path.join(OUT, "Assignment 1 - Individual Oral Scripts 两人各一份 (个人口语稿).docx")
    doc.save(path)
    return path

def htmlout():
    h = []
    h.append("<h1 class='title'>Optional-Oral Practice · 个人口语稿（两人各一份）</h1>")
    h.append("<p class='sub'>According to the essay - Odyssey of a New Writer, how did the writer find her agents? (retell the process)</p>")
    h.append("<p class='sub2'>Mass Media English · Unit 6 Film · textbook pp.91-93</p><hr class='rule'>")
    info = [
        ("作业名称", "Optional-Oral Practice（个人作业，不计入总成绩）"),
        ("作业形式", "个人作业 —— 两位同学各交一份，所以本文档给两份内容不同的稿子"),
        ("题目", "According to the essay - Odyssey of a New Writer, how did the writer find her agents? (retell the process)"),
        ("提交方式", "把对应版本的英文正文粘进作业框（或上传 docx/PDF），再上传对应的录音文件"),
        ("录音文件", "Version1-Full.mp3（沉稳男声 5 分 27 秒）／Version2-StudentB.mp3（优雅女声 6 分 20 秒）"),
        ("姓名/学号", "______________________________  /  ______________________________"),
    ]
    rows = "".join("<tr><td class='k'>" + esc(k) + "</td><td>" + esc(v) + "</td></tr>" for k, v in info)
    h.append("<table class='meta'>" + rows + "</table>")
    h.append("<h2 class='sec' style='color:#A83A2A'>重要提醒</h2><ul class='b'>")
    for x in [
      "这是个人作业：两位同学各交一份，文本必须不同。下面两份稿子讲的六个步骤完全一样，但开头、句子和结尾都不一样，甲交第一份、乙交第二份，不要互换。",
      "两份都是一个人的讲述（不是对话），一个人从头讲到底，时长都在老师要求之内。",
      "每段前面标了时间点，可对着录音练习；念的时候每句停半秒，控制在 130 词/分钟左右。",
      "专有名词照课文念：The Writer's Market、Writers Guild、development、Bats、Tri Star、one million dollars —— 这些是得分点。",
    ]:
        h.append("<li>" + esc(x) + "</li>")
    h.append("</ul>")
    for v, lines, words, segs in blocks():
        h.append("<div class='pagebreak'></div>")
        h.append("<h2 class='sec'>" + esc(v["who"]) + "</h2>")
        h.append("<p class='sub2'>录音声线：" + esc(v["voice"]) + "　｜　录音时长：" + esc(v["min"]) + "　｜　" + esc(v["note"]) + "</p>")
        h.append("<h3 class='sec'>逐段文案（带时间点，按 130 词/分钟估算）</h3>")
        for a, b, ln in segs:
            h.append("<p class='t'><span class='tm'>[%s-%s]　</span>%s</p>" % (a, b, esc(ln)))
        h.append("<p class='meta-line'>合计约 %d 词 ｜ 朗读约 %.1f 分钟（时间点仅供练习参考）</p>" % (words, words / 130.0))
    h.append("<div class='pagebreak'></div>")
    h.append("<h2 class='sec'>附：核心词汇表（两份稿子通用）</h2>")
    rows = ""
    for w, ipa, zh in KEYWORDS:
        rows += "<tr><td class='w'>" + esc(w) + "</td><td class='ipa'>" + esc(ipa) + "</td><td>" + esc(zh) + "</td></tr>"
    h.append("<table class='kw'><tr><th>Word</th><th>音标</th><th>中文释义</th></tr>" + rows + "</table>")
    h.append("<p class='meta-line'>课文出处：Mass Media English, Unit 6 Film, “Odyssey of a New Writer”, textbook pp.91-93。</p>")
    return ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>个人口语稿</title><style>" + CSS +
            "</style></head><body>" + "".join(h) + "</body></html>")

if __name__ == "__main__":
    print(docx())
    p = os.path.join(WORK, "ind.html")
    io.open(p, "w", encoding="utf-8").write(htmlout())
    print(p)
