# -*- coding: utf-8 -*-
import sys, os, html
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_common as B
import data_int as I
import backup_lines as BK

def backup_words(d):
    bk = BK.BACKUP.get(d["no"], {})
    return sum(len(B.plain(bk[k]["en"]).split()) for k in ("b1", "b2") if k in bk)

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
td.rep { color:#A83A2A; }
p.card { background:#F2F6FA; border:1px solid #D6E0EA; padding:6px 9px; margin:3px 0 8px 0; font-size:10pt; }
p.card b { color:#1F63A8; }
p.slot { font-size:9.5pt; margin:0; }
h2.sec, h3.sec { page-break-after: avoid; }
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

SHARED = [i for i in range(len(I.DIALOGUES[0]["lines"]))
           if len({B.plain(d["lines"][i][1]) for d in I.DIALOGUES}) == 1]

def wc(d):
    return sum(len(t.split()) for _, t in d["lines"])

def head_words(text, k=7):
    w = B.plain(text).split()
    return " ".join(w[:k]) + ("…" if len(w) > k else "")

def word_info(word):
    for d in I.DIALOGUES:
        for w, ipa, zh in d["words"]:
            if w.lower() == word.lower():
                return w, ipa, zh
    return word, "", ""

def build():
    total = sum(wc(d) for d in I.DIALOGUES)
    h = []
    h.append("<h1 class='title'>口语期末考试 · 六个话题整合稿（六篇共用一副骨架）</h1>")
    h.append("<p class='sub'>Six Topics, One Integrated Script · Every Part Stands on Its Own</p><hr class='rule'>")
    info = [
        ("适用教材", "Mass Media English（传媒英语，高等教育出版社）"),
        ("考试范围", "Unit 1 / Unit 2 / Unit 4 / Unit 5 / Unit 6 / SF and Technologies（六个话题全在本文档内）"),
        ("怎么用", "抽到哪题，就翻到那一页，从该页第一句开始演；每页自身完整，不依赖别的页"),
        ("每篇时长", "每篇 20 句、404–447 词，朗读 3.2–3.6 分钟，正好落在老师要求的 3–5 分钟里"),
        ("整合方式", "六篇共用一副 20 句骨架，其中 11 句一字不差地重复；每篇只替换 6 处内容"),
        ("总词数", "六篇正文合计 %d 词；共享骨架约占其中四分之一" % total),
        ("姓名/学号", "______________________________  /  ______________________________"),
    ]
    rows = "".join("<tr><td class='k'>" + esc(k) + "</td><td>" + esc(v) + "</td></tr>" for k, v in info)
    h.append("<table class='meta'>" + rows + "</table>")
    h.append("<h2 class='sec'>怎么整合的（背法说明）</h2><hr class='rule'><ul class='b'>")
    for x in [
      "六篇的骨架完全一样：20 个句子、20 个位置，一一对齐。第 1 句开场、第 2 句「Sure…」、第 3 句「Please go on.」……一直到第 20 句「Thank you. That’s very clear.」，六篇一字不差。",
      "其中 %d 句在六篇里完全相同（见附录二），你只要背熟这 %d 句 + 每篇的 6 处内容，六篇就都能开口。" % (len(SHARED), len(SHARED)),
      "每篇要单独替换的只有 6 处：三个分点（first / second / third point）、一句课文引文（Let me quote the textbook）、一个例子、你的看法、一句总结、一句串到别的话题。",
      "有四个词六篇反复出现：article（6 篇）、example（6 篇）、audience（6 篇）、user（4 篇）——每篇词汇表最后一列会写「复现：第 X 篇」，见过一次就不用再记。",
      "每篇结尾有一句「串到别的话题」，把六个话题连成一条线；考前通读一遍附录一的对照表，就知道每篇的六个位置分别放什么。",
    ]:
        h.append("<li>" + esc(x) + "</li>")
    h.append("</ul>")
    h.append("<h2 class='sec'>六篇一览</h2><hr class='rule'>")
    rows = ""
    for d in I.DIALOGUES:
        w = wc(d)
        bw = backup_words(d)
        rows += ("<tr><td><b>第 %d 题 ｜ %s</b></td><td>%s</td><td>%d + %d 词</td><td>%.1f → %.1f 分</td></tr>"
                 % (d["no"], esc(d["unit"]), esc(d["zh"]), w, bw, w / 130.0, (w + bw) / 110.0))
    h.append("<table class='four'><tr><th>单元</th><th>话题</th><th>词数</th><th>朗读时长</th></tr>" + rows + "</table>")

    for d in I.DIALOGUES:
        w = wc(d)
        wmap = {x[0].lower(): x for x in d["words"]}
        for _w, (_ipa, _zh) in BK.EXTRA_WORDS.items():
            wmap.setdefault(_w.lower(), (_w, _ipa, _zh))
        h.append("<div class='pagebreak'></div>")
        h.append("<h2 class='sec'>第 %d 题 ｜ %s  %s</h2>" % (d["no"], esc(d["unit"]), esc(d["en"])))
        h.append("<p class='tp'>" + esc(d["zh"]) + "</p>")
        h.append("<p class='q'>原题：" + esc(d["question"]) + "</p><hr class='rule'>")
        h.append("<h3 class='sec'>记忆卡（背这四行就够演这一篇）</h3>")
        h.append("<p class='card'>起头句：" + esc(B.plain(d["lines"][0][1])) +
                 "<br><b>三个分点：first point ｜ second point ｜ third point</b><br>收尾句：" + esc(B.plain(d["lines"][19][1])) +
                 "<br>串场句：" + esc(B.plain(d["lines"][18][1])) + "<br><b>备用句：每题 2 句（接例子后 + 接观点后，+100 词 ≈ +50 秒）</b>" + "</p>")
        h.append("<h3 class='sec'>原文要点（答题提示）</h3><ul class='b'>")
        for kp in d["key_points"]:
            h.append("<li>" + esc(kp) + "</li>")
        h.append("</ul>")
        h.append("<h3 class='sec'>对话正文 Dialogue</h3>")
        for spk, text in d["lines"]:
            h.append(BH.line_html(spk, text, wmap))
        bk = BK.BACKUP.get(d["no"], {})
        bw = backup_words(d)
        h.append("<h3 class='sec' style='color:#A83A2A'>备用句（时间有余就补上 · 时间紧就跳过，+%d 词 ≈ +%d 秒）</h3>"
                 % (bw, round(bw / 120.0 * 60)))
        for _bi, _bk in enumerate(("b1", "b2")):
            if _bk not in bk:
                continue
            _it = bk[_bk]
            h.append("<p class='tp'>备用 %d · %s</p>" % (_bi + 1, esc(_it["insert"])))
            h.append(BH.line_html("B", _it["en"], wmap))
        h.append("<h3 class='sec'>本篇词汇表（标「复现」的词在别的篇里也出现，见过一次就不用再记）</h3>")
        rows = ""
        for x, ipa, zh in d["words"]:
            rep = [n for n in sorted(SETS) if x.lower() in SETS[n] and n != d["no"]]
            note = ("→ 复现：第 " + "、".join(str(n) for n in rep) + " 篇") if rep else ""
            rows += ("<tr><td class='w'>" + esc(x) + "</td><td class='ipa'>" + esc(ipa) + "</td><td>" + esc(zh) +
                     "</td><td class='rep'>" + note + "</td></tr>")
        h.append("<table class='four'><tr><th>Word</th><th>音标</th><th>中文释义</th><th>复现</th></tr>" + rows + "</table>")
        h.append("<p class='meta-line'>本篇 %d 词 ＋ 备用句 %d 词 = %d 词 ｜ 20 句 ＋ 2 备用句 ｜ 朗读 %.1f 分（基础）／%.1f 分（加备用句，110 词/分）｜ A 提问 / B 阐述</p>"
                 % (w, bw, w + bw, w / 130.0, (w + bw) / 110.0))

    h.append("<div class='pagebreak'></div>")
    h.append("<h2 class='sec'>附录一：整合对照表（20 个位置 × 六篇，看一眼就懂每篇放什么）</h2><hr class='rule'>")
    rows = ""
    for i, slot in enumerate(I.SLOTS):
        name, desc, shared = slot
        kind = "六篇共用" if shared else "各篇不同"
        frag = "  ｜  ".join(head_words(d["lines"][i][1]) for d in I.DIALOGUES)
        rows += ("<tr><td><b>%d %s</b></td><td>%s</td><td>%s</td></tr>" % (i + 1, esc(name), kind, esc(frag)))
    h.append("<table class='four'><tr><th>位置</th><th>类型</th><th>六篇在这一格分别说什么（前 7 个词）</th></tr>" + rows + "</table>")

    h.append("<h2 class='sec'>附录二：六篇共享句清单（%d 句一字不差，背熟就够）</h2><hr class='rule'>" % len(SHARED))
    for k, i in enumerate(SHARED, 1):
        spk, text = I.DIALOGUES[0]["lines"][i]
        h.append("<p class='cue'><b>%d. %s: %s</b></p>" % (k, spk, esc(B.plain(text))))
    h.append("<p class='cue'>另外 4 句虽不逐字相同，但开头一样：「The first point is that…」、「The second point is that…」、「The third point is that…」、「So the short answer is: …」。</p>")

    h.append("<h2 class='sec'>附录三：通用复现词表</h2><hr class='rule'>")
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

    h.append("<h2 class='sec'>附录四：救场句与考场提示</h2><hr class='rule'><ul class='b'>")
    for x in ["Let me put it another way...", "The article says something like this...",
              "Let me give you one concrete example...", "If I remember correctly..."]:
        h.append("<li>" + esc(x) + "</li>")
    h.append("</ul><ul class='b'>")
    for x in [
      "抽到第 N 题 → 翻到第 N 题那页，从第一句起演；这一页自身完整。",
      "两人分工：A 负责提问与过渡句，B 负责三个分点；每篇 20 句，节奏一样，不容易乱。",
      "每篇基础 3.2–3.4 分钟；加上 2 句备用句约 4.6–5.0 分钟——时间够就补上，不够就跳过，正好卡在 3–5 分钟里。",
      "忘词时先看句下的「注：」中文提示词，再看附录二的共享句，接着往下说就行。",
    ]:
        h.append("<li>" + esc(x) + "</li>")
    h.append("</ul>")
    return ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>整合稿 v2</title><style>" + CSS +
            "</style></head><body>" + "".join(h) + "</body></html>")

if __name__ == "__main__":
    p = os.path.join(OUT, "work", "int2.html")
    open(p, "w", encoding="utf-8").write(build())
    print(p)
