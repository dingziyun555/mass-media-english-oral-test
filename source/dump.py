import re, sys
txt=open("work/ocr_all.txt", encoding="utf-8", errors="ignore").read()
parts=re.split(r"=====PAGE (\d+)=====", txt)
pages={}
for i in range(1,len(parts),2):
    pages[int(parts[i])]=parts[i+1]
spec=sys.argv[1]
for rng in spec.split(","):
    a,b=rng.split("-")
    for p in range(int(a), int(b)+1):
        print("----- PDF PAGE %d -----"%p)
        print(pages.get(p,"")[:2300])