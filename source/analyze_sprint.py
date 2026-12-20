# -*- coding: utf-8 -*-
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data_int as I
import build_common as B

def wc(t):
    return len(B.plain(t).split())

BLOCKS = {
 "open": [0], "sure": [1], "go": [2],
 "p1": [3], "p2": [4], "p3": [5],
 "quote": [6], "example": [7, 8, 9], "opinion": [10, 11, 12],
 "tip": [13, 14], "summary": [15, 16], "link": [17, 18, 19],
}
NAME = {
 "open":"起头句", "sure":"承接句", "go":"请继续",
 "p1":"第一点", "p2":"第二点", "p3":"第三点",
 "quote":"课文引用", "example":"具体例子", "opinion":"观点",
 "tip":"给学生的建议", "summary":"总结", "link":"串场+收尾",
}
rows = []
for d in I.DIALOGUES:
    L = d["lines"]
    tot = sum(wc(t) for _, t in L)
    blocks = []
    for k, idxs in BLOCKS.items():
        w = sum(wc(L[i][1]) for i in idxs)
        blocks.append((k, w))
    rows.append((d, tot, blocks))

print("=== 每题总词数与朗读时长 ===")
for d, tot, blocks in rows:
    print("%-28s %3d 词 | 130词/分 %4.1f 分 | 120词/分 %4.1f 分 | 100词/分 %4.1f 分"
          % (d["unit"]+" "+d["zh"], tot, tot/130.0, tot/120.0, tot/100.0))

print()
print("=== 只背骨架能不能撑 3 分钟（起头句+3点+例子+收尾，跳过引用/建议/串场）===")
for d, tot, blocks in rows:
    L = d["lines"]
    core_idx = [0,1,3,4,5,9,11,16]
    cw = sum(wc(L[i][1]) for i in core_idx)
    print("%-28s 核心 %3d 词 | 130词/分 %4.1f 分 | 120词/分 %4.1f 分" % (d["unit"], cw, cw/130.0, cw/120.0))

print()
print("=== 最小可上场版（起头句 + 3点各1句 + 1个例子 + 收尾）===")
for d, tot, blocks in rows:
    L = d["lines"]
    mini = wc(L[0][1]) + wc(L[1][1]) + wc(L[3][1]) + wc(L[4][1]) + wc(L[5][1]) + wc(L[9][1]) + wc(L[16][1])
    print("%-28s %3d 词 | 130词/分 %4.1f 分" % (d["unit"], mini, mini/130.0))

print()
print("=== 各块占时（以 Unit 1 为例，130 词/分）===")
d, tot, blocks = rows[0]
for k, w in blocks:
    print("  %-10s %3d 词  %4.1f 分" % (NAME[k], w, w/130.0))

print()
print("=== 六题合计 ===")
print("总词数", sum(t for _, t, _ in rows))
