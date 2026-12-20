# -*- coding: utf-8 -*-
import os
import sys, os, io, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data_int as I
import build_common as B
def wc(t): return len(B.plain(t).split())
out = {}
for d in I.DIALOGUES:
    L = d["lines"]
    a = sum(wc(t) for s, t in L if s == "A")
    b = sum(wc(t) for s, t in L if s == "B")
    cum = []
    c = 0
    for s, t in L:
        c += wc(t)
        cum.append(c)
    total = cum[-1]
    i360 = next((i for i, v in enumerate(cum) if v >= 360), None)
    i390 = next((i for i, v in enumerate(cum) if v >= 390), None)
    out[str(d["no"])] = {
        "unit": d["unit"], "zh": d["zh"], "total": total, "a": a, "b": b,
        "cum": cum, "lines": [[s, wc(t)] for s, t in L],
        "i360": (i360 + 1) if i360 is not None else None,
        "i390": (i390 + 1) if i390 is not None else None,
    }
    print("%-26s 全稿 %3d 词 (A %3d / B %3d) | 双人合计 130词/分 %.1f 分 | A 独讲 %.1f 分 | B 独讲 %.1f 分"
          % (d["unit"], total, a, b, total/130.0, a/130.0, b/130.0))
    print("    过 360 词(3分@120) 在第 %s 句；过 390 词(3分@130) 在第 %s 句；全稿 %d 词 ≈ %.1f 分@120 / %.1f 分@100"
          % (out[str(d["no"])]["i360"], out[str(d["no"])]["i390"], total, total/120.0, total/100.0))
print()
print("阈值：3分钟@130词/分=390词；@120=360词；4分钟@120=480词；5分钟@110=550词")
io.open(os.path.join(WORK_DIR, "timing.json"), "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False))
print("saved")
