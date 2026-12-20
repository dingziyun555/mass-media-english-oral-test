# -*- coding: utf-8 -*-
import re
from docx import Document
import build_common as B
d = Document('Oral Test 2026 - Pair Dialogue Scripts (Mass Media English).docx')
texts = [p.text for p in d.paragraphs]
missing = []
for dg in B.ALL_DLG:
    for sp, t in dg['lines']:
        expected = ''.join((v if k == 't' else v) for k, v in B.split_marks(t))
        norm = lambda s: re.sub(r'\s+', ' ', s).strip()
        hit = any(norm(expected) in norm(x) for x in texts)
        if not hit:
            missing.append((dg['no'], expected[:50]))
print('lines not found in docx:', len(missing), missing[:3])
print('total dialogue paragraphs in docx:', len(texts))