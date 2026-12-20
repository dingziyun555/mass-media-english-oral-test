# -*- coding: utf-8 -*-
import json, io, re, os, glob
snap = "/Users/mac/.minimax/v2/sessions/2026/12/14/19-43-55-948-session_bXZzXzkyYjNlZjM0NTgxYTRiODg4MGIyYzc0ZmI0OGJhNDZh/snapshots"
for f in sorted(glob.glob(os.path.join(snap, "*.jsonl"))):
    print("FILE", os.path.basename(f), os.path.getsize(f))
    for i, line in enumerate(io.open(f, encoding="utf-8")):
        line = line.strip()
        if not line:
            continue
        if '"image"' not in line and '"attachment"' not in line and '"images"' not in line:
            continue
        d = json.loads(line)
        s = json.dumps(d, ensure_ascii=False)
        # 打印含图片引用的片段
        for m in re.finditer(r'.{300}"(?:type|kind)"\s*:\s*"image.{500}', s):
            print("---", m.group(0)[:900].replace(chr(92)+"n", " "))
            break
