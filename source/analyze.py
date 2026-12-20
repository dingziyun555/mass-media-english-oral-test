import re
txt=open("work/ocr_all.txt", encoding="utf-8", errors="ignore").read()
parts=re.split(r"=====PAGE (\d+)=====", txt)
pages={}
for i in range(1,len(parts),2):
    pages[int(parts[i])]=parts[i+1]
print("max page ocrd:", max(pages) if pages else 0)
titles=["Mass Media and Information Age","Newspaper","Magazine","Radio","Television","Film","Internet","Advertising","Animation","Questionnaire","Media Literacy","Media Laws and Ethics","Media Economics","Culture and Culture Creative Industry","Science Fiction","SF and","technology"]
for t in titles:
    hits=[p for p,c in pages.items() if t.lower() in " ".join(c.split("\n")[:16]).lower()]
    print("%-38s -> %s" % (t, hits[:8]))
print("=== fiction mentions ===")
for p,c in sorted(pages.items()):
    for m in re.finditer(r"[^\n]*fiction[^\n]*", c, re.I):
        print(p, "|", m.group(0)[:110]); break