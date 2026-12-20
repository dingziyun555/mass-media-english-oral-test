# -*- coding: utf-8 -*-
import json, io, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_common as B
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

WORK = WORK_DIR
OUT = OUT_DIR
NL = chr(10)
D = json.load(io.open(os.path.join(WORK, "q3.json"), encoding="utf-8"))
S = D["scripts"]

JOBS = [
  ("A", "English_Trustworthy_Man", 0.97, "Assignment-2-Unit5-Q3-StudentA.mp3"),
  ("B", "English_Graceful_Lady", 0.95, "Assignment-2-Unit5-Q3-StudentB.mp3"),
]

def plain_text(key):
    paras = []
    for p in S[key]["paras"]:
        paras.append(NL.join(B.plain(en) for en, zh in p["sents"]))
    return (NL + NL).join(paras)

def call(args, path):
    p = os.path.join(WORK, path)
    io.open(p, "w", encoding="utf-8").write(json.dumps(args, ensure_ascii=False))
    r = subprocess.run(["mcode-tools", "connector", "call", "connector__matrix__batch_text_to_audio",
                        "--args-file", p], capture_output=True, text=True)
    raw = r.stdout + r.stderr
    m = re.search(r"\{.*\}", raw, re.S)
    if not m:
        return None, raw[:300]
    return json.loads(m.group(0)), ""

for key, voice, speed, outname in JOBS:
    text = plain_text(key)
    print(key, len(text.split()), "words ->", outname)
    args = {"requests": [{"text": text, "voice_id": voice, "speed": speed, "output_file": outname}]}
    d, err = call(args, "tts_q3_%s.json" % key)
    if d is None:
        print("  CALL FAILED", err)
        continue
    print("  success:", d.get("total_success"), "failed:", d.get("total_failed"))
    for it in d.get("success_items", []):
        g = subprocess.run(["mcode-tools", "get_asset_url", it["node_id"]], capture_output=True, text=True)
        gm = re.search(r"\{.*\}", g.stdout + g.stderr, re.S)
        if not gm:
            print("  no url")
            continue
        url = json.loads(gm.group(0)).get("download_url")
        dest = os.path.join(OUT, it["file_name"])
        subprocess.run(["curl", "-sSL", "-o", dest, url], capture_output=True, text=True)
        sz = os.path.getsize(dest) if os.path.exists(dest) else 0
        print("  downloaded", dest, sz, "bytes")
    for it in d.get("failed_items", []):
        print("  fail:", it.get("index"), it.get("error_msg"))
