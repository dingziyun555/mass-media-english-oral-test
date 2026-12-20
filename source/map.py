import re
txt=open("work/ocr_all.txt", encoding="utf-8", errors="ignore").read()
parts=re.split(r"=====PAGE (\d+)=====", txt)
pages={}
for i in range(1,len(parts),2):
    pages[int(parts[i])]=parts[i+1]
names=["Mass Media and Information Age","Newspaper","Magazine","Radio","Television","Film","Internet","Advertising","Animation","Questionnaire","Media Literacy","Media Laws and Ethics","Media Economics","Culture and Culture Creative Industry"]
print("=== unit title pages (top of page) ===")
for p in sorted(pages):
    head=[l.strip() for l in pages[p].split("\n")[:6] if l.strip()]
    joined=" | ".join(head)
    for n in names:
        if n.lower() in joined.lower():
            print(p, "->", n, "::", joined[:90]); break
print("=== occurrences of science / sci / cyber / robot ===")
for p in sorted(pages):
    c=pages[p]
    for kw in ["science fiction","sci-fi","robot","cyber","virtual reality","artificial intelligence"]:
        if kw in c.lower():
            print(p, kw); break