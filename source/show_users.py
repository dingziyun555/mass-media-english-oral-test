# -*- coding: utf-8 -*-
import json, io, re
f = "/Users/mac/.minimax/v2/sessions/2026/12/14/19-43-55-948-session_bXZzXzkyYjNlZjM0NTgxYTRiODg4MGIyYzc0ZmI0OGJhNDZh/messages.jsonl"
users = []
n = 0
for i, line in enumerate(io.open(f, encoding="utf-8")):
    line = line.strip()
    if not line:
        continue
    n += 1
    try:
        d = json.loads(line)
    except Exception:
        continue
    msg = d.get("message") or {}
    if msg.get("role") != "user":
        continue
    content = msg.get("content")
    txts = []
    imgs = []
    if isinstance(content, str):
        txts.append(content)
    elif isinstance(content, list):
        for b in content:
            if not isinstance(b, dict):
                continue
            t = b.get("type")
            if t == "text":
                txts.append(b.get("text", ""))
            elif t in ("image", "image_url", "input_image", "file"):
                imgs.append(json.dumps(b, ensure_ascii=False)[:300])
    users.append((i, d.get("timestamp") or d.get("createdAt") or "", txts, imgs))
print("total lines", n, "user msgs", len(users))
for i, ts, txts, imgs in users[-10:]:
    print("==== line", i, ts)
    for t in txts:
        if t.strip():
            print("   TXT:", t.strip()[:400])
    for im in imgs:
        print("   IMG:", im)
