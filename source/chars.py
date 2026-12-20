# -*- coding: utf-8 -*-
import io, collections
for fn in ('work/data_dlg_a.py','work/data_dlg_b.py'):
    src=io.open(fn,encoding='utf-8').read()
    c=collections.Counter(ch for ch in src if 0x27E0<=ord(ch)<=0x28FF or 0x2600<=ord(ch)<=0x27BF)
    print(fn, [(hex(ord(k)),k,v) for k,v in c.most_common(12)])