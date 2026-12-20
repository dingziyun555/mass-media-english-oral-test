# -*- coding: utf-8 -*-
import io, re
txt = io.open('work/ocr_all.txt', encoding='utf-8', errors='ignore').read()
parts = re.split(r'=====PAGE (\d+)=====', txt)
pages = {}
for i in range(1, len(parts), 2):
    pages[int(parts[i])] = parts[i+1]
hits = []
for p in sorted(pages):
    c = pages[p]
    for kw in ['idol', 'military staff', 'American idol']:
        if kw.lower() in c.lower():
            hits.append((p, kw))
            break
print('pages with idol/military:', hits[:40])
