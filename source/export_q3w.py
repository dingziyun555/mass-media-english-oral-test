# -*- coding: utf-8 -*-
import sys, os, io, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_common as B
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)
WORK = WORK_DIR
OUT = OUT_DIR
NL = chr(10)
D = json.load(io.open(os.path.join(WORK, "q3w.json"), encoding="utf-8"))
A = D["answer"]
paras = []
for p in A["paras"]:
    paras.append(NL.join(B.plain(en) for en, zh in p["sents"]))
txt = A["title_en"] + NL + NL + (NL + NL).join(paras) + NL
io.open(os.path.join(OUT, "Assignment-2-Unit5-Q3-Written-Answer.txt"), "w", encoding="utf-8").write(txt)
print("written txt:", len(txt.split()), "words")
