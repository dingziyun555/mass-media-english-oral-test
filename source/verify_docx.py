# -*- coding: utf-8 -*-
import sys
from docx import Document
OPEN = chr(0x27e6); CLOSE = chr(0x27e7)

def dump(path):
    d = Document(path)
    texts = [p.text for p in d.paragraphs]
    full = chr(10).join(texts)
    print('---', path)
    print('paragraphs:', len(texts), '| tables:', len(d.tables))
    print('leftover markers:', full.count(OPEN), full.count(CLOSE))
    print('header:', d.sections[0].header.paragraphs[0].text.strip()[:70])
    print('footer:', d.sections[0].footer.paragraphs[0].text.strip()[:70])
    print('first:', texts[0][:70])
    print('last :', [t for t in texts if t.strip()][-1][:70])
    return full

a = dump('Assignment 1 - How the Writer Found Her Agents (Mass Media English).docx')
b = dump('Oral Test 2026 - Pair Dialogue Scripts (Mass Media English).docx')
import build_common as B
missing = []
for dg in B.ALL_DLG:
    for sp, t in dg['lines']:
        plain = ''.join(v for k, v in B.split_marks(t) if k == 't')
        if plain not in b:
            missing.append((dg['no'], plain[:40]))
print('dialogue lines missing in docx:', len(missing), missing[:5])
print('key phrases present:', ('global village' in b), ('Writers Guild' in b), ('docu-soap' in b))