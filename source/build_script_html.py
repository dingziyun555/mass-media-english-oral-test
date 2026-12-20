# -*- coding: utf-8 -*-
import sys, os, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_flow_html as BH
import data_essay as E
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

WORK = WORK_DIR
OUT = OUT_DIR
CSS = BH.CSS + """
p.t { margin:0 0 6px 0; text-indent:2.2em; text-indent:-2.2em; }
p.t span.tm { color:#1F63A8; font-weight:bold; font-size:9pt; }
"""

def esc(s):
    return html.escape(s, quote=False)

def load(fn):
    t = open(os.path.join(WORK, fn), encoding="utf-8").read()
    lines = t.split(chr(10))
    if lines and lines[0].startswith("Essay - Odyssey"):
        lines = lines[1:]
    return [l.rstrip() for l in lines if l.strip()]

def mmss(s):
    return "%02d:%02d" % (int(s) // 60, int(s) % 60)

def build():
    h = []
    h.append("<h1 class='title'>Optional-Oral Practice · 录音文案（两版）</h1>")
    h.append("<p class='sub'>According to the essay - Odyssey of a New Writer, how did the writer find her agents? (retell the process)</p><hr class='rule'>")
    info = [
        ("作业名称", "Optional-Oral Practice（个人作业，不计入总成绩）"),
        ("题目", "According to the essay - Odyssey of a New Writer, how did the writer find her agents? (retell the process)"),
        ("课文出处", "Mass Media English, Unit 6 Film, 教材第 91-93 页"),
        ("提交内容", "两份：版本一完整版（书面提交 + 录音）、版本二精简版（口语提交 + 录音）"),
        ("录音文件", "Version1-Full.mp3（沉稳男声，约 7 分钟）／Version2-Short.mp3（优雅女声，约 3.5 分钟）"),
        ("姓名/学号", "______________________________  /  ______________________________"),
    ]
    rows = "".join("<tr><td class='k'>" + esc(k) + "</td><td>" + esc(v) + "</td></tr>" for k, v in info)
    h.append("<table class='meta'>" + rows + "</table>")
    h.append("<h2 class='sec'>怎么用这两份</h2><ul class='b'>")
    for x in [
      "版本一是完整书面版，词数接近作业要求的上限，用来提交文本；录音约 7 分钟，按老师要求可直接交。",
      "版本二是口语精简版，约 460 词、3 分半，讲完六个步骤就收尾，最适合口语作业或时间紧的时候用。",
      "两份录音可以直接播放，用来跟读、练发音和计时；文案每段前面标了时间点，方便你对着录音看进度。",
      "提交时把对应版本的英文正文粘进作业框（或者上传 docx/pdf），录音文件单独上传。",
    ]:
        h.append("<li>" + esc(x) + "</li>")
    h.append("</ul>")

    for fn, title, voice, note in [
        ("voice_v1.txt", "版本一 · 完整书面版（约 975 词 / 录音约 7 分钟）", "沉稳男声 English_Trustworthy_Man", "六个步骤全部展开，结尾给出五点心得与两句补充。"),
        ("voice_v2.txt", "版本二 · 口语精简版（约 460 词 / 录音约 3 分半）", "优雅女声 English_Graceful_Lady", "同样六个步骤，但每步压到两三句，适合口语场合。"),
    ]:
        lines = load(fn)
        words = sum(len(l.split()) for l in lines)
        h.append("<div class='pagebreak'></div>")
        h.append("<h2 class='sec'>" + esc(title) + "</h2>")
        h.append("<p class='sub2'>录音声线：" + esc(voice) + "　｜　" + esc(note) + "</p>")
        h.append("<h3 class='sec'>逐段文案（带时间点，按 135 词/分钟估算）</h3>")
        t0 = 0.0
        for ln in lines:
            seg = len(ln.split()) / 135.0
            h.append("<p class='t'><span class='tm'>[%s-%s]　</span>%s</p>" % (mmss(t0), mmss(t0 + seg), esc(ln)))
            t0 += seg
        h.append("<p class='meta-line'>合计约 %d 词 ｜ 朗读约 %.1f 分钟（时间点仅供练习参考）</p>" % (words, words / 135.0))

    h.append("<div class='pagebreak'></div>")
    h.append("<h2 class='sec'>附：书面提交稿（与第一版作业文档同内容，可直接誊写提交）</h2><hr class='rule'>")
    for kind, text in E.BODY:
        if kind == "h":
            h.append("<h3 class='sec'>" + esc(text) + "</h3>")
        else:
            h.append("<p class='body'>" + esc(text) + "</p>")
    h.append("<h3 class='sec'>关键词表（原文引用的核心词）</h3>")
    rows = ""
    for w, ipa, zh in E.WORDS:
        rows += "<tr><td class='w'>" + esc(w) + "</td><td class='ipa'>" + esc(ipa) + "</td><td>" + esc(zh) + "</td></tr>"
    h.append("<table class='vocab'><tr><th>Word</th><th>音标</th><th>中文释义</th></tr>" + rows + "</table>")
    return ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>录音文案</title><style>" + CSS +
            "</style></head><body>" + "".join(h) + "</body></html>")

if __name__ == "__main__":
    p = os.path.join(WORK, "script.html")
    open(p, "w", encoding="utf-8").write(build())
    print(p)
