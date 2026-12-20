# -*- coding: utf-8 -*-
import json, io, os, re, subprocess, sys
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

WORK = WORK_DIR
OUT = OUT_DIR

def clean(path):
    t = io.open(path, encoding="utf-8").read()
    lines = t.split(chr(10))
    if lines and lines[0].startswith("Essay - Odyssey"):
        lines = lines[1:]
    t = chr(10).join(lines)
    t = t.replace(" - ", ", ").replace(chr(8212), ",").replace(chr(8220), '"').replace(chr(8221), '"')
    return re.sub(r"\n{3,}", chr(10) * 2, t).strip()

JOBS = [
 {"file": "voice_v1.txt", "voices": ["English_Trustworthy_Man", "English_Diligent_Man"],
  "speed": 0.97, "out": "Assignment-1-Odyssey-of-a-New-Writer-Version1-Full.mp3"},
 {"file": "voice_v2.txt", "voices": ["English_Graceful_Lady", "English_Whispering_girl", "English_Gentle-voiced_man"],
  "speed": 0.95, "out": "Assignment-1-Odyssey-of-a-New-Writer-Version2-Short.mp3"},
]

def tts(text, voice, speed, out_file):
    args = {"requests": [{"text": text, "voice_id": voice, "speed": speed, "output_file": out_file}]}
    p = os.path.join(WORK, "tts_one.json")
    io.open(p, "w", encoding="utf-8").write(json.dumps(args, ensure_ascii=False))
    r = subprocess.run(["mcode-tools", "connector", "call", "connector__matrix__batch_text_to_audio",
                        "--args-file", p], capture_output=True, text=True)
    raw = r.stdout + r.stderr
    m = re.search(r"\{.*\}", raw, re.S)
    if not m:
        return None, "no json: " + raw[:200]
    d = json.loads(m.group(0))
    if d.get("success_items"):
        it = d["success_items"][0]
        return it, ""
    return None, str(d.get("message", ""))[:160]

results = []
for j in JOBS:
    text = clean(os.path.join(WORK, j["file"]))
    item = None
    for v in j["voices"]:
        item, err = tts(text, v, j["speed"], j["out"])
        if item:
            print("TTS ok:", j["out"], "voice:", v)
            break
        print("  voice failed:", v, "|", err)
    if not item:
        print("ALL VOICES FAILED for", j["out"])
        continue
    nid = item["node_id"]
    g = subprocess.run(["mcode-tools", "get_asset_url", nid], capture_output=True, text=True)
    gm = re.search(r"\{.*\}", g.stdout + g.stderr, re.S)
    if not gm:
        print("no url", nid); continue
    url = json.loads(gm.group(0)).get("download_url")
    dest = os.path.join(OUT, j["out"])
    subprocess.run(["curl", "-sSL", "-o", dest, url], capture_output=True, text=True)
    sz = os.path.getsize(dest) if os.path.exists(dest) else 0
    print("downloaded:", j["out"], sz, "bytes")
    results.append((j["out"], sz))
print(results)
