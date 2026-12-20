# -*- coding: utf-8 -*-
import sys, os, io, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
WORK = WORK_DIR
OUT = OUT_DIR
NL = chr(10)
D = json.load(io.open(os.path.join(WORK, "q3.json"), encoding="utf-8"))
S = D["scripts"]
import build_common as B
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

names = {"A": "Assignment-2-Unit5-Q3-StudentA.txt", "B": "Assignment-2-Unit5-Q3-StudentB.txt"}
bip = "Assignment-2-Unit5-Q3-两份带中文释义(背诵版).txt"
study = []
for key in ("A", "B"):
    sc = S[key]
    paras = []
    for p in sc["paras"]:
        paras.append(NL.join(B.plain(en) for en, zh in p["sents"]))
    txt = NL + NL + NL.join(paras) + NL
    io.open(os.path.join(OUT, names[key]), "w", encoding="utf-8").write(txt)
    n = sum(len(B.plain(en).split()) for p in sc["paras"] for en, zh in p["sents"])
    print(names[key], n, "words")
    study.append("=" * 60)
    study.append(sc["label"] + "   |   " + sc["voice"])
    study.append("=" * 60)
    study.append("")
    for p in sc["paras"]:
        study.append("【" + p["title"] + "】")
        for en, zh in p["sents"]:
            study.append(B.plain(en))
            study.append("    译：" + zh)
        study.append("")
    study.append("")
io.open(os.path.join(OUT, bip), "w", encoding="utf-8").write(NL.join(study))
print(bip)
