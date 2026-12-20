# -*- coding: utf-8 -*-
from docx import Document
d = Document('Oral Test 2026 - Pair Dialogue Scripts (Mass Media English).docx')
texts = [p.text for p in d.paragraphs]
for t in texts:
    if 'Print made us think' in t or 'Sure, it is not hard' in t:
        print(repr(t[:220]))
        print('---')
print('sample gloss paragraph:')
for t in texts:
    if t.startswith('注'):
        print(repr(t[:160])); break