# -*- coding: utf-8 -*-
import io
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_q3w.py")
t = io.open(p, encoding="utf-8").read()
reps = [
 ("pf.space_after = Pt(1)\n    pf.line_spacing = 1.35", "pf.space_after = Pt(0)\n    pf.line_spacing = 1.25"),
 ("pf.space_after = Pt(3)\n    pf.line_spacing = 1.25", "pf.space_after = Pt(2)\n    pf.line_spacing = 1.2"),
 ("pf.space_after = Pt(9)\n    pf.line_spacing = 1.25", "pf.space_after = Pt(6)\n    pf.line_spacing = 1.2"),
 ("        p.paragraph_format.space_before = Pt(6)\n        p.paragraph_format.space_after = Pt(3)\n        r = p.add_run(para[\"title\"])",
  "        p.paragraph_format.space_before = Pt(4)\n        p.paragraph_format.space_after = Pt(2)\n        r = p.add_run(para[\"title\"])"),
 ("p.en { margin:0 0 1px 0; padding-left:1.5em; text-indent:-1.5em; font-size:11pt; line-height:1.45; }",
  "p.en { margin:0 0 0 0; padding-left:1.5em; text-indent:-1.5em; font-size:11pt; line-height:1.28; }"),
 ("p.zh { margin:0 0 2px 0; padding-left:1.9em; font-size:9.5pt; color:#333; }",
  "p.zh { margin:0 0 1px 0; padding-left:1.9em; font-size:9.5pt; line-height:1.3; color:#333; }"),
 ("p.note { margin:0 0 10px 0; padding:3px 7px; background:#F7F9FB; font-size:8.8pt; color:#333; line-height:1.45; }",
  "p.note { margin:0 0 6px 0; padding:3px 7px; background:#F7F9FB; font-size:8.8pt; color:#333; line-height:1.3; }"),
 ("p.shead { font-size:11.5pt; font-weight:bold; color:#143A5E; margin:10px 0 3px 0; }",
  "p.shead { font-size:11.5pt; font-weight:bold; color:#143A5E; margin:7px 0 2px 0; }"),
]
for a, b in reps:
    if a not in t:
        print("MISS:", a.split(chr(10))[0][:60])
    t = t.replace(a, b)
io.open(p, "w", encoding="utf-8").write(t)
print("patched")
