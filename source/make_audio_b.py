# -*- coding: utf-8 -*-
import json, io, os, re, subprocess
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)
WORK = WORK_DIR
OUT = OUT_DIR

t = io.open(os.path.join(WORK, "voice_v2b.txt"), encoding="utf-8").read()
t = t.replace(" - ", ", ").replace(chr(8212), ",").replace(chr(8220), '"').replace(chr(8221), '"')
args = {"requests": [{"text": t, "voice_id": "English_Graceful_Lady", "speed": 0.95,
                      "output_file": "Assignment-1-Odyssey-of-a-New-Writer-Version2-StudentB.mp3"}]}
p = os.path.join(WORK, "tts_b.json")
io.open(p, "w", encoding="utf-8").write(json.dumps(args, ensure_ascii=False))
r = subprocess.run(["mcode-tools", "connector", "call", "connector__matrix__batch_text_to_audio",
                    "--args-file", p], capture_output=True, text=True)
raw = r.stdout + r.stderr
m = re.search(r"\{.*\}", raw, re.S)
d = json.loads(m.group(0))
print("success:", d.get("total_success"), "failed:", d.get("total_failed"))
for it in d.get("success_items", []):
    print("ok:", it["file_name"], it["node_id"])
    g = subprocess.run(["mcode-tools", "get_asset_url", it["node_id"]], capture_output=True, text=True)
    gm = re.search(r"\{.*\}", g.stdout + g.stderr, re.S)
    url = json.loads(gm.group(0)).get("download_url")
    dest = os.path.join(OUT, it["file_name"])
    subprocess.run(["curl", "-sSL", "-o", dest, url], capture_output=True, text=True)
    print("downloaded", dest, os.path.getsize(dest))
for it in d.get("failed_items", []):
    print("fail:", it.get("index"), it.get("error_msg"))
