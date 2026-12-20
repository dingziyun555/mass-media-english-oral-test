# -*- coding: utf-8 -*-
import sys, os, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_common as B
import data_essay as E
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

OUT = OUT_DIR

CSS = """
@page { size: A4; margin: 16mm 15mm 15mm 15mm; }
body { font-family: "Times New Roman", "Songti SC", "SimSun", serif; font-size: 11pt;
       line-height: 1.45; color: #1a1a1a; }
h1.title { font-size: 18pt; color: #143A5E; text-align: center; margin: 0 0 2px 0; }
p.sub { text-align: center; font-size: 11pt; color: #5A5A5A; font-style: italic; margin: 0 0 2px 0; }
p.sub2 { text-align: center; font-size: 10.5pt; color: #5A5A5A; margin: 0 0 8px 0; }
h2.sec { font-size: 13.5pt; color: #143A5E; margin: 12px 0 4px 0; }
h3.sec { font-size: 12.5pt; color: #143A5E; margin: 10px 0 3px 0; }
p.dh { font-size: 12pt; color: #1F63A8; font-weight: bold; margin: 0 0 6px 0; }
p.body { text-align: justify; text-indent: 2em; margin: 0 0 7px 0; }
hr.rule { border: 0; border-top: 1px solid #143A5E; margin: 4px 0 10px 0; }
table.meta { width: 100%; border-collapse: collapse; margin-bottom: 8px; }
table.meta td { border: 1px solid #BFCBD6; padding: 3px 6px; font-size: 10pt; vertical-align: top; }
table.meta td.k { background: #EDF2F7; color: #143A5E; font-weight: bold; width: 74px; }
table.vocab { width: 100%; border-collapse: collapse; margin: 4px 0 6px 0; }
table.vocab th { background: #143A5E; color: #fff; font-size: 10pt; border: 1px solid #9FB3C8;
                 padding: 3px 6px; text-align: left; }
table.vocab td { border: 1px solid #C9D4DF; font-size: 10pt; padding: 2px 6px; vertical-align: top; }
td.w { font-weight: bold; }
td.ipa { color: #0F7B6C; }
ul.b { margin: 2px 0 6px 0; padding-left: 1.1em; }
ul.b li { margin-bottom: 3px; }
ul.b li::marker { color: #1F63A8; }
div.box { background: #F2F6FA; border: 1px solid #D6E0EA; padding: 7px 9px; margin: 4px 0 8px 0; }
div.box .lab { color: #143A5E; font-weight: bold; }
p.q { margin: 2px 0; }
p.ln { margin: 0 0 1px 0; }
span.sp { font-weight: bold; }
span.sp.a { color: #1F63A8; }
span.sp.b { color: #A83A2A; }
span.ipa { color: #0F7B6C; font-size: 9pt; }
p.gloss { margin: 0 0 8px 0; padding: 3px 7px; background: #F7F9FB; font-size: 9pt;
          color: #444444; line-height: 1.4; }
p.gloss b { color: #0F7B6C; }
p.gloss span.w { color: #222; font-weight: bold; }
p.meta-line { font-size: 9.5pt; color: #5A5A5A; font-style: italic; margin-top: 4px; }
div.pagebreak { page-break-before: always; }
p.note { color: #A83A2A; font-weight: bold; margin-top: 8px; }
p.small { font-size: 9.5pt; color: #5A5A5A; }
"""

def esc(s):
    return html.escape(s, quote=False)

def marks_html(text):
    out = []
    for kind, val in B.split_marks(text):
        if kind == "t":
            out.append(esc(val))
        else:
            out.append("<b>" + esc(val) + "</b>")
    return "".join(out)

def marks_html_with_ipa(text, wmap):
    out = []
    for kind, val in B.split_marks(text):
        if kind == "t":
            out.append(esc(val))
        else:
            out.append("<b>" + esc(val) + "</b>")
            ent = B.lookup(val, wmap)
            if ent:
                out.append('<span class="ipa"> ' + esc(ent[1]) + "</span>")
    return "".join(out)

def gloss_html(tokens, wmap):
    seen = []
    for tok in tokens:
        ent = B.lookup(tok, wmap)
        if ent is None: continue
        if any(e[0].lower() == ent[0].lower() for e in seen): continue
        seen.append(ent)
    if not seen: return ""
    parts = []
    for w, ipa, zh in seen:
        parts.append('<span class="w">' + esc(w) + "</span> " + esc(ipa) + "  " + esc(zh))
    return '<p class="gloss"><b>注</b>  ' + "   ·   ".join(parts) + "</p>"

def page(title, body):
    return ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>" + esc(title) +
            "</title><style>" + CSS + "</style></head><body>" + body + "</body></html>")

def essay_html():
    b = []
    b.append("<h1 class='title'>" + esc(E.TITLE_EN) + "</h1>")
    b.append("<p class='sub'>" + esc(E.SUBTITLE) + "</p>")
    b.append("<p class='sub2' style='color:#1F63A8;font-weight:bold;font-style:normal;font-size:12.5pt'>" + esc(E.TITLE_ZH) + "</p>")
    b.append("<hr class='rule'>")
    rows = "".join("<tr><td class='k'>" + esc(k) + "</td><td>" + esc(v) + "</td></tr>" for k, v in E.META)
    b.append("<table class='meta'>" + rows + "</table>")
    for kind, text in E.BODY:
        if kind == "h":
            b.append("<h3 class='sec'>" + esc(text) + "</h3>")
        else:
            b.append("<p class='body'>" + esc(text) + "</p>")
    b.append("<div class='pagebreak'></div>")
    b.append("<h2 class='sec'>Key Words and Expressions</h2><hr class='rule'>")
    rows = ""
    for w, ipa, zh in E.WORDS:
        rows += "<tr><td class='w'>" + esc(w) + "</td><td class='ipa'>" + esc(ipa) + "</td><td>" + esc(zh) + "</td></tr>"
    b.append("<table class='vocab'><tr><th>Word</th><th>音标</th><th>中文释义</th></tr>" + rows + "</table>")
    b.append("<h3 class='sec'>附：课堂复述要点（60 秒版本，可直接背诵）</h3><hr class='rule'>")
    brief = [
      "She made a plan first: go to a cheap four-year college with a screenwriting department and write four good scripts.",
      "She used research: the Writer's Market (40,000 places to sell writing) and the Writers Guild list of literary agents.",
      "She wrote one short query letter and sent it to six of the ten agencies that welcome new writers; three weeks later she had her first agent.",
      "Her first agent was not good, but he sent her work out; a development executive then helped her find a second agent.",
      "Her own advice: ask development people for an opinion, not a sale, and ask them to recommend an agent who is taking new clients.",
      "Result: Bats was optioned, The Boy Who Eats Rocks was optioned by Tri Star, and her third script sold for one million dollars.",
    ]
    b.append("<ul class='b'>" + "".join("<li>" + esc(x) + "</li>" for x in brief) + "</ul>")
    b.append("<p class='note'>一句话总结：计划 + 准备 + 调研 + 一封查询信 + 坚持 + 善用人脉，再加上真正的好作品——这就是她找到经纪人的全过程。</p>")
    return page("How the Writer Found Her Agents", "".join(b))

def dlg_html():
    b = []
    total = sum(len(t.split()) for d in B.ALL_DLG for _, t in d["lines"])
    b.append("<h1 class='title'>传媒英语 · 口语期末考试 双人对话准备稿</h1>")
    b.append("<p class='sub'>Pair Dialogue Scripts for the Optional Oral Test (2026)</p>")
    b.append("<p class='sub2'>适用教材：Mass Media English（传媒英语，高等教育出版社）</p>")
    b.append("<hr class='rule'>")
    info = [
      ("考试范围", "Unit 1 / Unit 2 / Unit 4 / Unit 5 / Unit 6 / SF and Technologies（共 6 个题目）"),
      ("题型时长", "双人对话 3–5 分钟；每篇约 475–620 词，按 125 词/分钟计约 4 分钟"),
      ("语言难度", "以 3000–4000 频次段的常用词为主；句子短、口语化，便于朗读"),
      ("全文词数", "本稿 6 篇对话正文合计 %d 词（不含注释与词汇表）" % total),
      ("姓名/学号", "______________________________  /  ______________________________"),
      ("班级/日期", "______________________________  /  ______________________________"),
    ]
    rows = "".join("<tr><td class='k'>" + esc(k) + "</td><td>" + esc(v) + "</td></tr>" for k, v in info)
    b.append("<table class='meta'>" + rows + "</table>")
    b.append("<h2 class='sec'>使用说明</h2><hr class='rule'>")
    for x in [
      "每篇为 A、B 两个角色的完整对话，考场中两人分工朗读即可，A/B 角色可互换。",
      "正文中的重难词后面用小字标出国际音标；每句下方的灰色小字是本句重难词的中文释义，方便提词时快速回忆。",
      "每篇末尾附“本篇词汇表”（词 / 音标 / 释义），考前可直接照着复习，不必临场想词。",
      "“原文要点”给出的是课文原文的观点，考试时先说要点、再用自己的话展开，会显得更有依据。",
      "括号里的中文（涉及的中文品牌、影片名）不必翻译成英文，直接读英文名或拼音均可。",
    ]:
        b.append("<ul class='b'><li>" + esc(x) + "</li></ul>")
    b.append("<h2 class='sec'>目录</h2><hr class='rule'><ul class='b'>")
    for d in B.ALL_DLG:
        wc = sum(len(x.split()) for _, x in d["lines"])
        b.append("<li>对话 %d ｜ %s —— %s（%d 词，约 %.1f 分钟）</li>" % (d["no"], esc(d["unit"]), esc(d["topic_en"]), wc, wc / 125.0))
    b.append("</ul>")

    for d in B.ALL_DLG:
        wmap = {w[0].lower(): w for w in d["words"]}
        wc = sum(len(x.split()) for _, x in d["lines"])
        b.append("<div class='pagebreak'></div>")
        b.append("<h2 class='sec'>对话 %d ｜ %s</h2>" % (d["no"], esc(d["unit"])))
        b.append("<p class='dh'>" + esc(d["topic_en"]) + "  —  " + esc(d["topic_zh"]) + "</p>")
        b.append("<hr class='rule'>")
        b.append("<div class='box'><span class='lab'>题目 Question</span><p class='q'>" + esc(d["question_en"]) +
                 "</p><p class='q small'>中文题意：见上。答题时先给“原文要点”，再展开说明。</p></div>")
        b.append("<h3 class='sec'>原文要点（答题提示）</h3><ul class='b'>")
        for kp in d["key_points"]:
            b.append("<li>" + esc(kp) + "</li>")
        b.append("</ul>")
        b.append("<h3 class='sec'>对话正文 Dialogue</h3>")
        for spk, text in d["lines"]:
            cls = "a" if spk == "A" else "b"
            b.append('<p class="ln"><span class="sp ' + cls + '">' + spk + ':</span>  ' + marks_html_with_ipa(text, wmap) + "</p>")
            toks = [v for k, v in B.split_marks(text) if k == "m"]
            b.append(gloss_html(toks, wmap))
        b.append("<h3 class='sec'>本篇词汇表 Vocabulary</h3>")
        rows = ""
        for w, ipa, zh in d["words"]:
            rows += "<tr><td class='w'>" + esc(w) + "</td><td class='ipa'>" + esc(ipa) + "</td><td>" + esc(zh) + "</td></tr>"
        b.append("<table class='vocab'><tr><th>Word</th><th>音标</th><th>中文释义</th></tr>" + rows + "</table>")
        b.append("<p class='meta-line'>本篇 %d 词 ｜ %d 个回合 ｜ 预计朗读约 %.1f 分钟 ｜ 建议 A 提问、B 阐述，第 2 段互换</p>"
                 % (wc, len(d["lines"]), wc / 125.0))
        if d.get("trim"):
            b.append("<p class='meta-line' style='color:#A83A2A'>裁剪提示：" + esc(d["trim"]) + "</p>")

    b.append("<div class='pagebreak'></div>")
    b.append("<h2 class='sec'>考场搭档小贴士</h2><hr class='rule'>")
    for x in [
      "时间分配：开场 30 秒说明题目与课文要点，中间 3 分钟对话，结尾 30 秒总结一句。",
      "语速控制：每句读完停半秒，给搭档接话的时间；生僻词放慢，重读词读轻快。",
      "临场救场：忘词时可以说 “Let me put it another way…” 或 “The article says…” 重新起头。",
      "务必提到教材依据：每题至少引用一处课文原话或观点，例如 McLuhan 的 “the medium is the message”。",
      "关于 SF and Technologies：本题不来自本教材 14 个单元，是课程补充题目，按科技公司从科幻汲灵感的通识思路作答即可。",
    ]:
        b.append("<ul class='b'><li>" + esc(x) + "</li></ul>")
    return page("口语期末考试 双人对话准备稿", "".join(b))

if __name__ == "__main__":
    p1 = os.path.join(OUT, "work", "essay.html"); open(p1, "w", encoding="utf-8").write(essay_html())
    p2 = os.path.join(OUT, "work", "dlg.html"); open(p2, "w", encoding="utf-8").write(dlg_html())
    print(p1); print(p2)
