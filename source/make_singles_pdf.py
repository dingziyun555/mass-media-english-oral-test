# -*- coding: utf-8 -*-
import os, io, subprocess, glob, sys
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_flow as BF
import data_flow as F
import build_single as BS
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
OUT = OUT_DIR

def stamp(src, dst, footer):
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
    return total

for b in F.BLOCKS:
    unit, zh, en = BS.TITLES[b['no']]
    html_src = os.path.join(OUT, 'work', 'single_%d.html' % b['no'])
    raw_pdf = os.path.join(OUT, 'work', 'single_%d.pdf' % b['no'])
    r = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox',
                        '--no-pdf-header-footer', '--print-to-pdf=' + raw_pdf, 'file://' + html_src],
                       capture_output=True, text=True)
    base = '口语单题稿%d_%s_%s' % (b['no'], unit.replace(' ', ''), zh.replace(' ', ''))
    final = os.path.join(OUT, base + '.pdf')
    n = stamp(raw_pdf, final, 'Mass Media English  |  Oral Exam 2026  |  Topic %d' % b['no'])
    print(base + '.pdf', n, 'pages')
