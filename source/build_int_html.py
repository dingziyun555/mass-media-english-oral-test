# -*- coding: utf-8 -*-
import sys, os, html
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_common as B
import data_int as I
import build_flow_html as BH
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

OUT = OUT_DIR
CSS = BH.CSS + """
table.four { width:100%; border-collapse:collapse; margin:4px 0 8px 0; }
table.four th { background:#143A5E; color:#fff; font-size:9.5pt; border:1px solid #9FB3C8; padding:3px 5px; text-align:left; }
table.four td { border:1px solid #C9D4DF; font-size:9.5pt; padding:2px 5px; vertical-align:top; }
td.rep { color:#A83A2A; font-size:9pt; }
p.card { background:#F2F6FA; border:1px solid #D6E0EA; padding:6px 9px; margin:3px 0 8px 0; font-size:10pt; }
p.card b { color:#1F63A8; }
"""

def esc(s):
    return html.escape(s, quote=False)

SETS = {}
for d in I.DIALOGUES:
    s = set()
    for _, t in d["lines"]:
        for k, v in B.split_marks(t):
            if k == "m":
                s.add(v.lower())
    SETS[d["no"]] = s

def word_info(word):
    for d in I.DIALOGUES:
        for w, ipa, zh in d["words"]:
            if w.lower() == word.lower():
                return w, ipa, zh
    return word, "", ""

def build():
    total = sum(sum(len(t.split()) for _, t in d["lines"]) for d in I.DIALOGUES)
    h = []
    h.append("<h1 class='title'>口语期末考试 · 六个话题整合稿（每篇单独可用）</h1>")
    h.append("<p class='sub'>Six Topics in One Document · Each Part Stands on Its Own</p><hr class='rule'>")
    info = [
        ("适用教材", "Mass Media English（传媒英语，高等教育出版社）"),
        ("考试范围", "Unit 1 / Unit 2 / Unit 4 / Unit 5 / Unit 6 / SF and Technologies（六个话题全在本文档内）"),
        ("怎么用", "抽到哪题，就翻到那一页，从该页第一句开始演；每一页都是完整的一篇，不需要别的页配合"),
        ("总词数", "六篇正文合计 %d 词；单篇 288–360 词，朗读约 2.3–2.9 分钟" % total),
        ("记忆设计", "六篇复用同一套 13 句固定句式；反复出现的词在词汇表里标出复现篇数"),
        ("姓名/学号", "______________________________  /  ______________________________"),
    ]
    rows = "".join("<tr><td class='k'>" + esc(k) + "</td><td>" + esc(v) + "</td></tr>" for k, v in info)
    h.append("<table class='meta'>" + rows + "</table>")
    h.append("<h2 class='sec'>六篇一览</h2><hr class='rule'>")
    rows = ""
    for d in I.DIALOGUES:
        w = sum(len(t.split()) for _, t in d["lines"])
        rows += ("<tr><td><b>第 %d 题 ｜ %s</b></td><td>%s</td><td>%d 词</td><td>约 %.1f 分钟</td></tr>"
                 % (d["no"], esc(d["unit"]), esc(d["zh"]), w, w / 125.0))
    h.append("<table class='four'><tr><th>单元</th><th>话题</th><th>篇幅</th><th>朗读时长</th></tr>" + rows + "</table>")

    for d in I.DIALOGUES:
        w = sum(len(t.split()) for _, t in d["lines"])
        wmap = {x[0].lower(): x for x in d["words"]}
        h.append("<div class='pagebreak'></div>")
        h.append("<h2 class='sec'>第 %d 题 ｜ %s  %s</h2>" % (d["no"], esc(d["unit"]), esc(d["en"])))
        h.append("<p class='tp'>" + esc(d["zh"]) + "</p>")
        h.append("<p class='q'>原题：" + esc(d["question"]) + "</p><hr class='rule'>")
        h.append("<h3 class='sec'>记忆卡（只背这三行）</h3>")
        h.append("<p class='card'>起头句：" + esc(B.plain(d["lines"][0][1])) + "<br>收尾句：" + esc(B.plain(d["lines"][-1][1])) +
                 "<br><b>三个分点：first point ｜ second point ｜ third point</b></p>")
        h.append("<h3 class='sec'>原文要点（答题提示）</h3><ul class='b'>")
        for kp in d["key_points"]:
            h.append("<li>" + esc(kp) + "</li>")
        h.append("</ul>")
        h.append("<h3 class='sec'>对话正文 Dialogue</h3>")
        for spk, text in d["lines"]:
            h.append(BH.line_html(spk, text, wmap))
        h.append("<h3 class='sec'>本篇词汇表（标“复现”的词在别的篇里也出现，见过一次就不用再记）</h3>")
        rows = ""
        for x, ipa, zh in d["words"]:
            rep = [n for n in sorted(SETS) if x.lower() in SETS[n] and n != d["no"]]
            note = ("　→ 复现：第 " + "、".join(str(n) for n in rep) + " 篇") if rep else ""
            rows += ("<tr><td class='w'>" + esc(x) + "</td><td class='ipa'>" + esc(ipa) + "</td><td>" + esc(zh) +
                     "</td><td class='rep'>" + note + "</td></tr>")
        h.append("<table class='four'><tr><th>Word</th><th>音标</th><th>中文释义</th><th>复现</th></tr>" + rows + "</table>")
        h.append("<p class='meta-line'>本篇 %d 词 ｜ %d 个回合 ｜ 朗读约 %.1f 分钟 ｜ A 提问 / B 阐述，说到第二节互换角色</p>"
                 % (w, len(d["lines"]), w / 125.0))

    h.append("<div class='pagebreak'></div>")
    h.append("<h2 class='sec'>附录一：六篇通用句式模板（背熟这一套，六篇都能套）</h2><hr class='rule'>")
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
    rows = "".join("<tr><td><b>" + esc(a) + "</b></td><td>" + esc(b) + "</td></tr>" for a, b in template)
    h.append("<table class='four'><tr><th>轮次</th><th>固定说法（六篇完全一样）</th></tr>" + rows + "</table>")
    h.append("<h2 class='sec'>附录二：通用复现词表（两篇以上都出现，背一次就够）</h2><hr class='rule'>")
    cnt = Counter()
    for no, s in SETS.items():
        for x in s:
            cnt[x] += 1
    rows = ""
    for word, n in sorted(cnt.items(), key=lambda x: (-x[1], x[0])):
        if n < 2:
            continue
        w0, ipa, zh = word_info(word)
        nums = [x for x in sorted(SETS) if word in SETS[x]]
        rows += ("<tr><td class='w'>" + esc(w0) + "</td><td class='ipa'>" + esc(ipa) + "</td><td>" + esc(zh) +
                 "</td><td class='rep'>第 " + "、".join(str(x) for x in nums) + " 篇</td></tr>")
    h.append("<table class='four'><tr><th>Word</th><th>音标</th><th>中文释义</th><th>出现在</th></tr>" + rows + "</table>")
    h.append("<h2 class='sec'>附录三：忘词时的救场句与考场提示</h2><hr class='rule'>")
    h.append("<ul class='b'>")
    for x in ["Let me put it another way...", "The article says something like this...",
              "Let me give you one concrete example...", "If I remember correctly..."]:
        h.append("<li>" + esc(x) + "</li>")
    h.append("</ul><ul class='b'>")
    for x in [
      "抽到第 N 题 → 翻到第 N 题那页，从第一句起演；这一页自身完整，不依赖其他页。",
      "两人都先背附录一的句式模板，再背每篇的三个分点；内容用中文提示词现场组织。",
      "每篇 2.3–2.9 分钟；若老师说不够 3 分钟，把下一页那一篇接上即可（题目不同也接得上，只要换开场句）。",
      "语速 125 词/分钟，每句读完停半秒；句下的“注：”行就是忘词时的中文提示。",
    ]:
        h.append("<li>" + esc(x) + "</li>")
    h.append("</ul>")
    return ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>整合稿</title><style>" + CSS +
            "</style></head><body>" + "".join(h) + "</body></html>")

if __name__ == "__main__":
    p = os.path.join(OUT, "work", "int.html")
    open(p, "w", encoding="utf-8").write(build())
    print(p)
