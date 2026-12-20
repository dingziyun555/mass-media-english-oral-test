# -*- coding: utf-8 -*-
import sys, os, html
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import build_common as B
import data_int as I
import backup_lines as BK

def backup_words(d):
    bk = BK.BACKUP.get(d["no"], {})
    return sum(len(B.plain(bk[k]["en"]).split()) for k in ("b1", "b2") if k in bk)

import build_flow as BF
import build_flow_html as BH
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

OUT = OUT_DIR
NAVY = RGBColor(0x14, 0x3A, 0x5E)
HL = RGBColor(0xA8, 0x3A, 0x2A)

SETS = {}
for d in I.DIALOGUES:
    s = set()
    for _, t in d["lines"]:
        for k, v in B.split_marks(t):
            if k == "m":
                s.add(v.lower())
    SETS[d["no"]] = s

def shared_indices():
    n = len(I.DIALOGUES[0]["lines"])
    return [i for i in range(n) if len({B.plain(d["lines"][i][1]) for d in I.DIALOGUES}) == 1]

SHARED = shared_indices()

def words_count(d):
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

def cells_row(table, values, widths, bold_first=False, size=9.5):
    cells = table.add_row().cells
    for i, v in enumerate(values):
        cells[i].text = ""
        pp = cells[i].paragraphs[0]
        pp.paragraph_format.space_after = Pt(1); pp.paragraph_format.line_spacing = 1.2
        rr = pp.add_run(str(v)); B.style_run(rr, size, bold=(bold_first and i == 0))
        cells[i].width = Cm(widths[i])
    return cells

def make_table(doc, headers, widths, size=9.5):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ""
        pp = c.paragraphs[0]; pp.paragraph_format.space_after = Pt(2)
        rr = pp.add_run(h); B.style_run(rr, size, bold=True, color=RGBColor(0xFF,0xFF,0xFF))
        B.shade(c, '143A5E')
        c.width = Cm(widths[i])
    return t

def build_docx():
    total = sum(words_count(d) for d in I.DIALOGUES)
    doc = B.setup_doc("int2")
    sec = doc.sections[0]
    B.add_header(sec, "Mass Media English  |  Oral Exam 2026  |  Six Topics, One Integrated Script")
    B.add_page_number_footer(sec, "口语整合稿 v2 · 六篇共用同一副骨架")

    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("口语期末考试 · 六个话题整合稿（六篇共用一副骨架）"); B.style_run(r, 16, bold=True, color=NAVY)
    p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(8)
    r = p2.add_run("Six Topics, One Integrated Script · Every Part Stands on Its Own"); B.style_run(r, 10.5, italic=True, color=B.GREY)
    BF.hr(doc)

    info = [
        ("适用教材", "Mass Media English（传媒英语，高等教育出版社）"),
        ("考试范围", "Unit 1 / Unit 2 / Unit 4 / Unit 5 / Unit 6 / SF and Technologies（六个话题全在本文档内）"),
        ("怎么用", "抽到哪题，就翻到那一页，从该页第一句开始演；每页自身完整，不依赖别的页"),
        ("每篇时长", "每篇 20 句、404–447 词（另有 2 句备用句 99–104 词）：基础朗读 3.2–3.4 分钟，加上备用句约 4.6–5.0 分钟，正好落在老师要求的 3–5 分钟里"),
        ("整合方式", "六篇共用一副 20 句骨架，其中 11 句一字不差地重复；每篇只替换 6 处内容"),
        ("总词数", "六篇正文合计 %d 词；共享骨架约占其中三分之一" % total),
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
    r = p.add_run("怎么整合的（背法说明）"); B.style_run(r, 13, bold=True, color=NAVY)
    BF.hr(doc, after=4)
    BF.bullets(doc, [
        "六篇的骨架完全一样：20 个句子、20 个位置，一一对齐。第 1 句开场、第 2 句「Sure…」、第 3 句「Please go on.」……一直到第 20 句「Thank you. That’s very clear.」，六篇一字不差。",
        "其中 %d 句在六篇里完全相同（见附录二），你只要背熟这 %d 句 + 每篇的 6 处内容，六篇就都能开口。",
        "每篇要单独替换的只有 6 处：三个分点（first / second / third point）、一句课文引文（Let me quote the textbook）、一个例子、你的看法、一句总结、一句串到别的话题。",
        "有四个词六篇反复出现：article（6 篇）、example（6 篇）、audience（6 篇）、user（4 篇）——每篇词汇表最后一列会写“复现：第 X 篇”，见过一次就不用再记。",
        "每篇结尾有一句“串到别的话题”，把六个话题连成一条线；考前通读一遍附录一的对照表，就知道每篇的六个位置分别放什么。",
    ], size=10.5)

    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(3)
    r = p.add_run("六篇一览"); B.style_run(r, 13, bold=True, color=NAVY)
    BF.hr(doc, after=4)
    tb = make_table(doc, ["单元", "话题", "词数", "朗读时长"], [3.4, 6.4, 2.2, 2.6])
    for d in I.DIALOGUES:
        w = words_count(d)
        bw = backup_words(d)
        cells_row(tb, ["第 %d 题 ｜ %s" % (d["no"], d["unit"]), d["zh"], "%d + %d 词" % (w, bw),
                       "%.1f → %.1f 分" % (w / 130.0, (w + bw) / 110.0)],
                  [3.4, 6.4, 2.2, 2.6], bold_first=True)

    for d in I.DIALOGUES:
        w = words_count(d)
        wmap = {x[0].lower(): x for x in d["words"]}
        for _w, (_ipa, _zh) in BK.EXTRA_WORDS.items():
            wmap.setdefault(_w.lower(), (_w, _ipa, _zh))
        doc.add_page_break()
        p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
        r = p.add_run("第 %d 题 ｜ %s  %s" % (d["no"], d["unit"], d["en"])); B.style_run(r, 13, bold=True, color=NAVY)
        p2 = doc.add_paragraph(); p2.paragraph_format.space_after = Pt(2)
        r = p2.add_run(d["zh"]); B.style_run(r, 11, bold=True, color=B.BLUE)
        p3 = doc.add_paragraph(); p3.paragraph_format.space_after = Pt(4)
        r = p3.add_run("原题：" + d["question"]); B.style_run(r, 9.5, italic=True, color=B.GREY)
        BF.hr(doc, after=5)

        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(3)
        r = p.add_run("记忆卡（背这四行就够演这一篇）"); B.style_run(r, 11.5, bold=True, color=NAVY)
        card = [("起头句：" + B.plain(d["lines"][0][1]), False, None),
                ("三个分点：first point ｜ second point ｜ third point", True, B.BLUE),
                ("收尾句：" + B.plain(d["lines"][19][1]), False, None),
                ("串场句：" + B.plain(d["lines"][18][1]), False, None),
                ("备用句：每题 2 句（接例子后 + 接观点后，+100 词 ≈ +50 秒）", True, B.BLUE)]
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
            BF.line_para(doc, "B", _it["en"], wmap)

        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(5); p.paragraph_format.space_after = Pt(3)
        r = p.add_run("本篇词汇表（标“复现”的词在别的篇里也出现，见过一次就不用再记）"); B.style_run(r, 11.5, bold=True, color=NAVY)
        tb3 = make_table(doc, ["Word", "音标", "中文释义", "复现"], [3.4, 3.2, 5.4, 3.6])
        for x, ipa, zh in d["words"]:
            rep = [n for n in sorted(SETS) if x.lower() in SETS[n] and n != d["no"]]
            note = ("→ 复现：第 " + "、".join(str(n) for n in rep) + " 篇") if rep else ""
            cells_row(tb3, [x, ipa, zh, note], [3.4, 3.2, 5.4, 3.6], bold_first=True)
        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(5)
        r = p.add_run("本篇 %d 词 ＋ 备用句 %d 词 = %d 词 ｜ 20 句 ＋ 2 备用句 ｜ 朗读 %.1f 分（基础）／%.1f 分（加备用句，110 词/分）｜ A 提问 / B 阐述" % (w, bw, w + bw, w / 130.0, (w + bw) / 110.0))
        B.style_run(r, 9.5, italic=True, color=B.GREY)

    doc.add_page_break()
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("附录一：整合对照表（20 个位置 × 六篇，看一眼就懂每篇放什么）"); B.style_run(r, 13, bold=True, color=NAVY)
    BF.hr(doc, after=4)
    tb4 = make_table(doc, ["位置", "类型", "六篇在这一格分别说什么（前 7 个词）"], [2.2, 2.2, 11.2])
    for i, slot in enumerate(I.SLOTS):
        name, desc, shared = slot
        kind = "六篇共用" if shared else "各篇不同"
        frag = "  ｜  ".join(head_words(d["lines"][i][1]) for d in I.DIALOGUES)
        cells_row(tb4, ["%d %s" % (i + 1, name), kind, frag], [2.2, 2.2, 11.2], bold_first=True, size=9)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("附录二：六篇共享句清单（%d 句一字不差，背熟就够）" % len(SHARED)); B.style_run(r, 13, bold=True, color=NAVY)
    BF.hr(doc, after=4)
    for k, i in enumerate(SHARED, 1):
        spk, text = I.DIALOGUES[0]["lines"][i]
        pp = doc.add_paragraph()
        pp.paragraph_format.left_indent = Cm(0.8); pp.paragraph_format.first_line_indent = Cm(-0.8)
        pp.paragraph_format.space_after = Pt(3); pp.paragraph_format.line_spacing = 1.3
        rr = pp.add_run("%d. " % k); B.style_run(rr, 10.5, bold=True, color=HL)
        rr2 = pp.add_run("%s: %s" % (spk, B.plain(text))); B.style_run(rr2, 10.5)
    pp = doc.add_paragraph(); pp.paragraph_format.space_before = Pt(4)
    rr = pp.add_run("另外 4 句虽不逐字相同，但开头一样：「The first point is that…」、「The second point is that…」、「The third point is that…」、「So the short answer is: …」。")
    B.style_run(rr, 10, italic=True, color=B.GREY)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("附录三：通用复现词表"); B.style_run(r, 13, bold=True, color=NAVY)
    BF.hr(doc, after=4)
    cnt = Counter()
    for no, s in SETS.items():
        for x in s:
            cnt[x] += 1
    tb5 = make_table(doc, ["Word", "音标", "中文释义", "出现在"], [3.4, 3.2, 5.4, 3.6])
    for word, n in sorted(cnt.items(), key=lambda x: (-x[1], x[0])):
        if n < 2:
            continue
        w0, ipa, zh = word_info(word)
        nums = [x for x in sorted(SETS) if word in SETS[x]]
        cells_row(tb5, [w0, ipa, zh, "第 " + "、".join(str(x) for x in nums) + " 篇"], [3.4, 3.2, 5.4, 3.6], bold_first=True)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4)
    r = p.add_run("附录四：救场句与考场提示"); B.style_run(r, 13, bold=True, color=NAVY)
    BF.hr(doc, after=4)
    BF.bullets(doc, ["Let me put it another way...",
                      "The article says something like this...",
                      "Let me give you one concrete example...",
                      "If I remember correctly..."], size=10.5)
    BF.bullets(doc, [
        "抽到第 N 题 → 翻到第 N 题那页，从第一句起演；这一页自身完整。",
        "两人分工：A 负责提问与过渡句，B 负责三个分点；每篇 20 句，节奏一样，不容易乱。",
        "每篇基础 3.2–3.4 分钟；加上 2 句备用句约 4.6–5.0 分钟——时间够就补上，不够就跳过，正好卡在 3–5 分钟里。",
        "忘词时先看句下的“注：”中文提示词，再看附录二的共享句，接着往下说就行。",
    ], size=10.5)

    path = os.path.join(OUT, "Oral Test 2026 - Six Topics in One Script (整合稿 v2).docx")
    doc.save(path)
    return path

if __name__ == "__main__":
    print(build_docx())
