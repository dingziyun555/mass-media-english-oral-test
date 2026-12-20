# -*- coding: utf-8 -*-
import json, io, os, glob, re
root = "/Users/mac/.minimax/v2/sessions/2026/12/18"
for f in sorted(glob.glob(os.path.join(root, "**", "messages.jsonl"), recursive=True)):
    print("FILE:", f)
    for i, line in enumerate(io.open(f, encoding="utf-8")):
        line = line.strip()
        if not line:
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        s = json.dumps(d, ensure_ascii=False)
        role = ""
        m = re.search(r'"role"\s*:\s*"([^"]+)"', s)
        if m:
            role = m.group(1)
        if role != "user":
            continue
        # 找出图片/附件引用
        imgs = re.findall(r'"(?:image|images|attachments|files|media|filePath|path|url)"\s*:\s*"([^"]{4,200})"', s)
        texts = re.findall(r'"(?:text|content|message)"\s*:\s*"([^"]{1,300})"', s)
        print("---- line", i, "role", role, "len", len(s))
        for t in texts[:6]:
            print("   TXT:", t[:220])
        for t2 in imgs[:6]:
            print("   IMG:", t2[:200])
