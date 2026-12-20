# -*- coding: utf-8 -*-
import json, io, os, base64
snap = "/Users/mac/minimax/English/work/snapshot.jsonl"
out = "/Users/mac/minimax/English/work/shots"
os.makedirs(out, exist_ok=True)
found = []
for li, line in enumerate(io.open(snap, encoding="utf-8")):
    line = line.strip()
    if not line or '"image"' not in line:
        continue
    try:
        d = json.loads(line)
    except Exception:
        continue
    def walk(o):
        if isinstance(o, dict):
            if o.get("type") == "image" and isinstance(o.get("data"), str) and len(o["data"]) > 5000:
                found.append((li, o["data"]))
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(d)
print("images found:", len(found))
for idx, (li, b64) in enumerate(found[-8:]):
    try:
        raw = base64.b64decode(b64)
    except Exception as e:
        print("decode fail", e)
        continue
    ext = ".jpg" if raw[:2] == b"\xff\xd8" else ".png"
    p = os.path.join(out, "shot_%d%s" % (idx, ext))
    io.open(p, "wb").write(raw)
    print(p, len(raw), "line", li)
