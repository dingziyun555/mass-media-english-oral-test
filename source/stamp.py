# -*- coding: utf-8 -*-
import io
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

def stamp(src, dst, footer):
    r = PdfReader(src)
    w = float(r.pages[0].mediabox.width); h = float(r.pages[0].mediabox.height)
    total = len(r.pages)
    out = PdfWriter()
    for i, page in enumerate(r.pages):
        buf = io.BytesIO()
        c = canvas.Canvas(buf, pagesize=(w, h))
        c.setFont('Helvetica', 8)
        c.setFillGray(0.42)
        c.drawCentredString(w / 2.0, 10 * mm, footer + '     |     Page %d / %d' % (i + 1, total))
        c.showPage(); c.save()
        buf.seek(0)
        page.merge_page(PdfReader(buf).pages[0])
        out.add_page(page)
    with open(dst, 'wb') as f:
        out.write(f)
    return dst, total

jobs = [
    ('work/essay.pdf', 'Assignment 1 - How the Writer Found Her Agents (Mass Media English).pdf',
     'Mass Media English  |  Optional - Oral Practice  |  Assignment'),
    ('work/dlg.pdf', 'Oral Test 2026 - Pair Dialogue Scripts (Mass Media English).pdf',
     'Mass Media English  |  Oral Exam 2026  |  Pair Dialogues'),
]
for src, name, footer in jobs:
    print(stamp(src, name, footer))
