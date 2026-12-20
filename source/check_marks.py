# -*- coding: utf-8 -*-
import re, io
M = chr(0x27e6)
for fn in ('work/data_dlg_a.py', 'work/data_dlg_b.py', 'work/build_common.py'):
    src = io.open(fn, encoding='utf-8').read()
    print(fn, 'MARK literal present:', 'u27e6' in src)
    for i, line in enumerate(src.split(chr(10)), 1):
        c = line.count(M)
        if c and c % 2 == 1:
            print('   ODD at line', i, ':', line.strip()[:120])