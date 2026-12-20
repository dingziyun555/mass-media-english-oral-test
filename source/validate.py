# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_common as B
bad = []
for d in B.ALL_DLG:
    wm = {w[0].lower(): w for w in d['words']}
    for sp, t in d['lines']:
        for kind, val in B.split_marks(t):
            if kind == 'm' and B.lookup(val, wm) is None:
                bad.append((d['no'], val))
print('unmatched marked tokens:', bad)
