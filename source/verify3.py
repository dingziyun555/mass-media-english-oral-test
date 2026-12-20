# -*- coding: utf-8 -*-
import re
from docx import Document
import build_common as B
d = Document('Oral Test 2026 - Pair Dialogue Scripts (Mass Media English).docx')
texts = [p.text for p in d.paragraphs]
clean = [re.sub(r'\s*/[^/]+/\s*', ' ', t) for t in texts]
norm = lambda s: re.sub(r'\s+', ' ', s).strip()
missing = []
for dg in B.ALL_DLG:
    for sp, t in dg['lines']:
        expected = norm(''.join(v for k, v in B.split_marks(t)))
        if not any(expected in norm(x) for x in clean):
            missing.append((dg['no'], expected[:50]))
print('lines not found after stripping IPA:', len(missing), missing[:3])
ipa_count = sum(t.count('/') for t in texts)
print('IPA marks in docx body:', ipa_count)