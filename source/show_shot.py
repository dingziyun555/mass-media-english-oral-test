# -*- coding: utf-8 -*-
import json, io, re
f = "/Users/mac/.minimax/v2/sessions/2026/12/18/04-41-44-049-session_bXZzXzM0YjI1MGQ5NDYxMDRkYzRhNzY5MGU5OWM3YTc5NTJk/messages.jsonl"
lines = [l for l in io.open(f, encoding="utf-8") if l.strip()]
d5 = json.loads(lines[4])
print("=== LINE 5 ===")
print(json.dumps(d5, ensure_ascii=False)[:3000])
print()
d1 = json.loads(lines[0])
s = json.dumps(d1, ensure_ascii=False)
print("=== LINE 1: choose-one context ===")
for kw in ["Choose one", "questions below", "idols", "Unit 5"]:
    for m in re.finditer(re.escape(kw), s):
        a = max(0, m.start()-300)
        print("---", kw, "---")
        print(s[a:m.start()+300].replace("\\n", " "))
        break
print()
print("=== image-ish keys in line1 ===")
for m in re.finditer(r'"(?:image|image_url|attachment|mimeType|file_name|localPath|storagePath|uri)"\s*:\s*"([^"]{4,220})"', s):
    print(m.group(0)[:260])
