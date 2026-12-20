# -*- coding: utf-8 -*-
import io, sys
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

src, dst, footer = sys.argv[1], sys.argv[2], sys.argv[3]
r = PdfReader(src)
w = float(r.pages[0].mediabox.width); h = float(r.pages[0].mediabox.height)
total = len(r.pages); out = PdfWriter()
for i, page in enumerate(r.pages):
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(w, h))
    c.setFont('Helvetica', 8); c.setFillGray(0.42)
    c.drawCentredString(w / 2.0, 10 * mm, footer + '     |     Page %d / %d' % (i + 1, total))
    c.showPage(); c.save(); buf.seek(0)
    page.merge_page(PdfReader(buf).pages[0])
    out.add_page(page)
with open(dst, 'wb') as f:
    out.write(f)
print(dst, total, 'pages')
