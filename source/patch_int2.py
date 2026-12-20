# -*- coding: utf-8 -*-
import io
p = 'work/build_int2.py'
src = io.open(p, encoding='utf-8').read()
old_marker = '六篇的骨架完全一样'
new_line = '        ' + chr(34) + '六篇的骨架完全一样：20 个句子、20 个位置，一一对齐。第 1 句开场、第 2 句「Sure…」、第 3 句「Please go on.」……一直到第 20 句「Thank you. That’s very clear.」，六篇一字不差。' + chr(34) + ','
lines = src.split(chr(10))
out = []
for ln in lines:
    if old_marker in ln and ln.strip().startswith(chr(34)):
        out.append(new_line)
    else:
        out.append(ln)
io.open(p, 'w', encoding='utf-8').write(chr(10).join(out))
print('patched')
