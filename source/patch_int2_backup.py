# -*- coding: utf-8 -*-
import io, os
import os
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "")

def apply(fn, pairs):
    p = os.path.join(W, fn)
    t = io.open(p, encoding="utf-8").read()
    for old, new in pairs:
        c = t.count(old)
        if c != 1:
            print("!! [%s] count=%d : %s" % (fn, c, old.split(chr(10))[0][:70]))
            continue
        t = t.replace(old, new, 1)
    io.open(p, "w", encoding="utf-8").write(t)
    print("patched", fn)

HELPER = """

def backup_words(d):
    bk = BK.BACKUP.get(d["no"], {})
    return sum(len(B.plain(bk[k]["en"]).split()) for k in ("b1", "b2") if k in bk)
"""

CARD_OLD = 'esc(B.plain(d["lines"][18][1])) + "</p>")'
CARD_NEW = 'esc(B.plain(d["lines"][18][1])) + "<br><b>备用句：每题 2 句（接例子后 + 接观点后，+100 词 ≈ +50 秒）</b>" + "</p>")'

apply("build_int2_html.py", [
 ("import data_int as I",
  "import data_int as I\nimport backup_lines as BK" + HELPER),
 ("""        rows += ("<tr><td><b>第 %d 题 ｜ %s</b></td><td>%s</td><td>%d 词</td><td>约 %.1f 分钟</td></tr>"
                 % (d["no"], esc(d["unit"]), esc(d["zh"]), w, w / 125.0))""",
  """        bw = backup_words(d)
        rows += ("<tr><td><b>第 %d 题 ｜ %s</b></td><td>%s</td><td>%d + %d 词</td><td>%.1f → %.1f 分</td></tr>"
                 % (d["no"], esc(d["unit"]), esc(d["zh"]), w, bw, w / 130.0, (w + bw) / 110.0))"""),
 ("""        wmap = {x[0].lower(): x for x in d["words"]}""",
  """        wmap = {x[0].lower(): x for x in d["words"]}
        for _w, (_ipa, _zh) in BK.EXTRA_WORDS.items():
            wmap.setdefault(_w.lower(), (_w, _ipa, _zh))"""),
 ("""        h.append("<h3 class='sec'>对话正文 Dialogue</h3>")
        for spk, text in d["lines"]:
            h.append(BH.line_html(spk, text, wmap))""",
  """        h.append("<h3 class='sec'>对话正文 Dialogue</h3>")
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
            h.append(BH.line_html("B", _it["en"], wmap))"""),
 ("""        h.append("<p class='meta-line'>本篇 %d 词 ｜ 20 句 ｜ 朗读约 %.1f 分钟 ｜ A 提问 / B 阐述</p>" % (w, w / 125.0))""",
  """        h.append("<p class='meta-line'>本篇 %d 词 ＋ 备用句 %d 词 = %d 词 ｜ 20 句 ＋ 2 备用句 ｜ 朗读 %.1f 分（基础）／%.1f 分（加备用句，110 词/分）｜ A 提问 / B 阐述</p>"
                 % (w, bw, w + bw, w / 130.0, (w + bw) / 110.0))"""),
 (CARD_OLD, CARD_NEW),
 ("""每篇 3.2–3.6 分钟，已在 3–5 分钟内，不必再接下一题。""",
  """每篇基础 3.2–3.4 分钟；加上 2 句备用句约 4.6–5.0 分钟——时间够就补上，不够就跳过，正好卡在 3–5 分钟里。"""),
])

apply("build_int2.py", [
 ("import data_int as I",
  "import data_int as I\nimport backup_lines as BK" + HELPER),
 ("""        ("每篇时长", "每篇 20 句、404–447 词，朗读 3.2–3.6 分钟，正好落在老师要求的 3–5 分钟里"),""",
  """        ("每篇时长", "每篇 20 句、404–447 词（另有 2 句备用句 99–104 词）：基础朗读 3.2–3.4 分钟，加上备用句约 4.6–5.0 分钟，正好落在老师要求的 3–5 分钟里"),"""),
 ("""        cells_row(tb, ["第 %d 题 ｜ %s" % (d["no"], d["unit"]), d["zh"], "%d 词" % w, "约 %.1f 分钟" % (w / 125.0)],
                  [3.4, 6.4, 2.2, 2.6], bold_first=True)""",
  """        bw = backup_words(d)
        cells_row(tb, ["第 %d 题 ｜ %s" % (d["no"], d["unit"]), d["zh"], "%d + %d 词" % (w, bw),
                       "%.1f → %.1f 分" % (w / 130.0, (w + bw) / 110.0)],
                  [3.4, 6.4, 2.2, 2.6], bold_first=True)"""),
 ("""        wmap = {x[0].lower(): x for x in d["words"]}""",
  """        wmap = {x[0].lower(): x for x in d["words"]}
        for _w, (_ipa, _zh) in BK.EXTRA_WORDS.items():
            wmap.setdefault(_w.lower(), (_w, _ipa, _zh))"""),
 ("""        for spk, text in d["lines"]:
            BF.line_para(doc, spk, text, wmap)""",
  """        for spk, text in d["lines"]:
            BF.line_para(doc, spk, text, wmap)
        bk = BK.BACKUP.get(d["no"], {})
        bw = backup_words(d)
        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8); p.paragraph_format.space_after = Pt(3)
        r = p.add_run("备用句（时间有余就补上 · 时间紧就跳过，+%d 词 ≈ +%d 秒）" % (bw, round(bw / 120.0 * 60)))
        B.style_run(r, 11.5, bold=True, color=HL)
        for _bi, _bk in enumerate(("b1", "b2")):
            if _bk not in bk:
                continue
            _it = bk[_bk]
            p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
            r = p.add_run("备用 %d · %s" % (_bi + 1, _it["insert"]))
            B.style_run(r, 9.5, bold=True, color=HL)
            BF.line_para(doc, "B", _it["en"], wmap)"""),
 ("""        r = p.add_run("本篇 %d 词 ｜ 20 句 ｜ 朗读约 %.1f 分钟 ｜ A 提问 / B 阐述" % (w, w / 125.0))""",
  """        r = p.add_run("本篇 %d 词 ＋ 备用句 %d 词 = %d 词 ｜ 20 句 ＋ 2 备用句 ｜ 朗读 %.1f 分（基础）／%.1f 分（加备用句，110 词/分）｜ A 提问 / B 阐述" % (w, bw, w + bw, w / 130.0, (w + bw) / 110.0))"""),
 ("""                ("串场句：" + B.plain(d["lines"][18][1]), False, None)]""",
  """                ("串场句：" + B.plain(d["lines"][18][1]), False, None),
                ("备用句：每题 2 句（接例子后 + 接观点后，+100 词 ≈ +50 秒）", True, B.BLUE)]"""),
 ("""每篇 3.2–3.6 分钟，已在 3–5 分钟内，不必再接下一题。""",
  """每篇基础 3.2–3.4 分钟；加上 2 句备用句约 4.6–5.0 分钟——时间够就补上，不够就跳过，正好卡在 3–5 分钟里。"""),
])
