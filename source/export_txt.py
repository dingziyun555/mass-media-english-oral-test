# -*- coding: utf-8 -*-
import io, os
pairs = [('work/voice_v1.txt', 'Assignment 1 - Version 1 script (完整版).txt'),
         ('work/voice_v2.txt', 'Assignment 1 - Version 2 script (精简版).txt')]
for src, dst in pairs:
    t = io.open(src, encoding='utf-8').read()
    lines = t.split(chr(10))
    if lines and lines[0].startswith('Essay - Odyssey'):
        lines = lines[1:]
    t = chr(10).join(l.rstrip() for l in lines).strip()
    io.open(dst, 'w', encoding='utf-8').write(t + chr(10))
    print(dst, len(t.split()), 'words')
