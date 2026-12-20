# -*- coding: utf-8 -*-
import io, ast
p = 'work/build_int2.py'
src = io.open(p, encoding='utf-8').read()
Q = chr(34)
new_line = ('    rr = pp.add_run(' + Q +
             '另外 4 句虽不逐字相同，但开头一样：「The first point is that…」、「The second point is that…」、「The third point is that…」、「So the short answer is: …」。' + Q + ')')
lines = src.split(chr(10))
out = []
for ln in lines:
    if '另外 4 句虽不逐字相同' in ln:
        out.append(new_line)
    else:
        out.append(ln)
io.open(p, 'w', encoding='utf-8').write(chr(10).join(out))
try:
    ast.parse(io.open(p, encoding='utf-8').read())
    print('syntax OK')
except SyntaxError as e:
    print('still broken:', e.lineno, e.text)
