# -*- coding: utf-8 -*-
import sys, os, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_common as B
import data_flow as F
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

OUT = OUT_DIR
CSS = """
@page { size: A4; margin: 16mm 15mm 15mm 15mm; }
body { font-family: "Times New Roman", "Songti SC", "SimSun", serif; font-size: 11pt; line-height: 1.45; color:#1a1a1a; }
h1.title { font-size: 17pt; color:#143A5E; text-align:center; margin:0 0 3px 0; }
p.sub { text-align:center; font-size:10.5pt; color:#5A5A5A; font-style:italic; margin:0 0 8px 0; }
h2.sec { font-size:13pt; color:#143A5E; margin:12px 0 4px 0; }
h3.sec { font-size:11.5pt; color:#143A5E; margin:9px 0 3px 0; }
hr.rule { border:0; border-top:1px solid #143A5E; margin:4px 0 9px 0; }
table.meta { width:100%; border-collapse:collapse; margin-bottom:8px; }
table.meta td { border:1px solid #BFCBD6; padding:3px 6px; font-size:10pt; vertical-align:top; }
table.meta td.k { background:#EDF2F7; color:#143A5E; font-weight:bold; width:68px; }
table.map { width:100%; border-collapse:collapse; margin:4px 0 8px 0; }
table.map th { background:#143A5E; color:#fff; font-size:9.5pt; border:1px solid #9FB3C8; padding:3px 5px; text-align:left; }
table.map td { border:1px solid #C9D4DF; font-size:9.5pt; padding:2px 5px; vertical-align:top; }
table.vocab { width:100%; border-collapse:collapse; margin:3px 0 5px 0; }
table.vocab th { background:#143A5E; color:#fff; font-size:10pt; border:1px solid #9FB3C8; padding:3px 6px; text-align:left; }
table.vocab td { border:1px solid #C9D4DF; font-size:10pt; padding:2px 6px; vertical-align:top; }
td.w { font-weight:bold; }
td.ipa { color:#0F7B6C; }
ul.b { margin:2px 0 6px 0; padding-left:1.1em; }
ul.b li { margin-bottom:3px; }
ul.b li::marker { color:#1F63A8; }
p.ln { margin:0 0 1px 0; }
span.sp { font-weight:bold; }
span.sp.a { color:#1F63A8; }
span.sp.b { color:#A83A2A; }
span.ipa { color:#0F7B6C; font-size:9pt; }
p.gloss { margin:0 0 8px 0; padding:3px 7px; background:#F7F9FB; font-size:9pt; color:#444; line-height:1.4; }
p.gloss b { color:#0F7B6C; }
p.gloss span.w { color:#222; font-weight:bold; }
p.meta-line { font-size:9.5pt; color:#5A5A5A; font-style:italic; margin:4px 0 0 0; }
p.cue { margin:1px 0 1px 0.6em; font-size:10.5pt; }
p.cue.kw { color:#1F63A8; font-weight:bold; }
div.pagebreak { page-break-before: always; }
p.star { font-size:12pt; font-weight:bold; color:#143A5E; margin:8px 0 2px 0; }
p.tp { font-size:10.5pt; font-weight:bold; color:#1F63A8; margin:0 0 2px 0; }
p.q { font-size:9.5pt; font-style:italic; color:#5A5A5A; margin:0 0 4px 0; }
"""

def esc(s):
    return html.escape(s, quote=False)

def marks(text, wmap):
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

def line_html(spk, text, wmap):
    cls = "a" if spk == "A" else "b"
    toks = [v for k, v in B.split_marks(text) if k == "m"]
    return ('<p class="ln"><span class="sp ' + cls + '">' + spk + ':</span>  ' + marks(text, wmap) + "</p>" + gloss_html(toks, wmap))

def build():
    tw = sum(len(t.split()) for _, t in F.INTRO) + sum(len(t.split()) for _, t in F.CLOSING)
    for b in F.BLOCKS:
        tw += sum(len(t.split()) for _, t in b["lines"])
    b = []
    b.append("<h1 class='title'>口语期末考试 · 通稿版双人对话（六个话题连成一篇）</h1>")
    b.append("<p class='sub'>One Continuous Script for All Six Topics</p><hr class='rule'>")
    info = [
      ("适用教材", "Mass Media English（传媒英语，高等教育出版社）"),
      ("考试范围", "Unit 1 / Unit 2 / Unit 4 / Unit 5 / Unit 6 / SF and Technologies"),
      ("通稿结构", "六个话题连成一篇连续对话；抽到哪题，就从对应小节第一句开始演"),
      ("总词数", "正文 %d 词（不含注释与词汇表）；每节约 260–315 词，约 2.1–2.5 分钟" % tw),
      ("考场用法", "演完抽到的那一节若时间不够，就顺着过渡句演下一节，自然演到 4–5 分钟"),
      ("姓名/学号", "______________________________  /  ______________________________"),
    ]
    rows = "".join("<tr><td class='k'>" + esc(k) + "</td><td>" + esc(v) + "</td></tr>" for k, v in info)
    b.append("<table class='meta'>" + rows + "</table>")
    b.append("<h2 class='sec'>记忆地图：只背这一张就够</h2><hr class='rule'><ul class='b'>")
    for x in [
      "每一节都是同一个结构：提问句 → 分点回答 → 例子 → 收尾一句。只要记住“起头句 + 4 个关键词”，中间的话可以临场说。",
      "抽到第 N 题，就从★第 N 节的第一句开始；两人分工：A 提问、B 阐述，说到第二节互换。",
      "小节与小节之间已经写好过渡句，直接顺着念下去就行，不用另想连接词。",
      "忘词时先说“注：”那一行的中文提示词，再接着往下说，不会冷场。",
    ]:
        b.append("<li>" + esc(x) + "</li>")
    b.append("</ul>")
    b.append("<h3 class='sec'>记忆地图 Memory Map</h3><hr class='rule'>")
    rows = ""
    for bl in F.BLOCKS:
        w = sum(len(t.split()) for _, t in bl["lines"])
        rows += ("<tr><td><b>★ 第 %d 节<br>%s</b></td><td>%s</td><td>%s</td><td>%d 词<br>约 %.1f 分钟</td></tr>"
                 % (bl["no"], esc(bl["unit"]), esc(B.plain(bl["lines"][0][1])), esc(bl["anchors"]), w, w / 125.0))
    b.append("<table class='map'><tr><th>小节</th><th>起头句（背这一句）</th><th>四个关键词</th><th>篇幅</th></tr>" + rows + "</table>")

    b.append("<div class='pagebreak'></div>")
    b.append("<h1 class='title'>提词卡（可单独打印这一页带上考场）</h1>")
    b.append("<p class='sub'>Cue Card · 只看起头句和关键词</p><hr class='rule'>")
    for bl in F.BLOCKS:
        b.append("<p class='star'>★ 第 %d 节 · %s</p>" % (bl["no"], esc(bl["topic_zh"])))
        b.append("<p class='cue'>起头句：" + esc(B.plain(bl["lines"][0][1])) + "</p>")
        b.append("<p class='cue kw'>关键词：" + esc(bl["anchors"]) + "</p>")
        b.append("<p class='cue'>收尾句：" + esc(B.plain(bl["lines"][-1][1])) + "</p>")
    b.append("<h3 class='sec'>救场句（忘词就说这句，然后接下面的关键词）</h3><hr class='rule'>")
    for x in F.RESCUE:
        b.append("<p class='cue'>" + esc(x) + "</p>")

    b.append("<div class='pagebreak'></div>")
    b.append("<h2 class='sec'>通稿正文 The Script</h2><hr class='rule'>")
    b.append("<h3 class='sec'>开场 Opening</h3>")
    for spk, text in F.INTRO:
        b.append(line_html(spk, text, {}))
    for bl in F.BLOCKS:
        wmap = {w[0].lower(): w for w in bl["words"]}
        w = sum(len(t.split()) for _, t in bl["lines"])
        b.append("<p class='star'>★ 第 %d 节 ｜ %s</p>" % (bl["no"], esc(bl["unit"])))
        b.append("<p class='tp'>" + esc(bl["topic_en"]) + "  —  " + esc(bl["topic_zh"]) + "</p>")
        b.append("<p class='q'>题目：" + esc(bl["question"]) + "</p>")
        for spk, text in bl["lines"]:
            b.append(line_html(spk, text, wmap))
        b.append("<h3 class='sec'>本节词汇表 Vocabulary</h3>")
        rows = ""
        for w2, ipa, zh in bl["words"]:
            rows += "<tr><td class='w'>" + esc(w2) + "</td><td class='ipa'>" + esc(ipa) + "</td><td>" + esc(zh) + "</td></tr>"
        b.append("<table class='vocab'><tr><th>Word</th><th>音标</th><th>中文释义</th></tr>" + rows + "</table>")
        b.append("<p class='meta-line'>本节 %d 词 ｜ 约 %.1f 分钟 ｜ 关键词：%s</p>" % (w, w / 125.0, esc(bl["anchors"])))
    b.append("<h3 class='sec'>结尾 Closing</h3>")
    for spk, text in F.CLOSING:
        b.append(line_html(spk, text, {}))
    b.append("<h2 class='sec'>考场提示</h2><hr class='rule'><ul class='b'>")
    for x in [
      "只演抽到的那一节：约 2.1–2.5 分钟；如果老师说时间不够，顺着过渡句演下一节，合计 4–5 分钟正好。",
      "两人分工：A 负责提问和过渡句，B 负责分点回答；第二节开始交换角色。",
      "每节先给“关键词”再给例子，先说课文观点再展开，考官能听出你读的是课文。",
      "不要背课文原句，背“起头句 + 关键词 + 一个例子”就够了；原文引用只保留 McLuhan 那一句。",
      "语速按 125 词/分钟控制，每句读完停半秒，留出接话时间。",
    ]:
        b.append("<li>" + esc(x) + "</li>")
    b.append("</ul>")
    return ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>通稿版</title><style>" + CSS +
            "</style></head><body>" + "".join(b) + "</body></html>")

if __name__ == "__main__":
    p = os.path.join(OUT, "work", "flow.html")
    open(p, "w", encoding="utf-8").write(build())
    print(p)
