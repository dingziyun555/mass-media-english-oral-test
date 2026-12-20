# -*- coding: utf-8 -*-
from docx import Document
d = Document('Oral Test 2026 - Pair Dialogue Scripts (Mass Media English).docx')
ps = d.paragraphs
for i, p in enumerate(ps[:40]):
    print(i, repr(p.text[:70]))