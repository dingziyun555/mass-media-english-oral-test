import re
txt=open("work/ocr_all.txt", encoding="utf-8", errors="ignore").read()
parts=re.split(r"=====PAGE (\d+)=====", txt)
pages={}
for i in range(1,len(parts),2):
    pages[int(parts[i])]=parts[i+1]
for p in range(81,84):
    print("----- PDF PAGE %d -----"%p)
    print(pages.get(p,"")[:2400])