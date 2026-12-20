# -*- coding: utf-8 -*-
import sys, os, io, json, re
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)
WORK = WORK_DIR
P = os.path.join(WORK, "q3.json")
D = json.load(io.open(P, encoding="utf-8"))
V = D["vocab"]

EXTRA = {
  "idol": ["/ˈaɪdəl/", "n. 偶像"],
  "nurses": ["/nɜːsɪz/", "n. 护士（复数）"],
  "volunteers": ["/ˌvɒlənˈtɪəz/", "n. 志愿者（复数）"],
  "shelters": ["/ˈʃeltəz/", "n. 收容所（复数）"],
  "mail carriers": ["/ˈmeɪl ˌkæriəz/", "n. 邮递员（复数）"],
  "crossing guards": ["/ˈkrɒsɪŋ ɡɑːdz/", "n. 路口值勤员（复数）"],
  "celebrities": ["/səˈlebrətiz/", "n. 名人；明星（复数）"],
  "mission workers": ["/ˈmɪʃən ˈwɜːrkərz/", "n. 传教工作者"],
  "worshiping": ["/ˈwɜːʃɪpɪŋ/", "v. 崇拜（现在分词）"],
  "retired": ["/rɪˈtaɪəd/", "v. 退休（过去式）"],
  "foster parent": ["/ˈfɒstə ˌpeərənt/", "n. 寄养父母"],
}
for k, v in EXTRA.items():
    V.setdefault(k, v)

ORDER = ["community health centre", "mission workers", "mail carriers", "crossing guards",
         "foster parents", "foster parent", "look up to", "inner-city", "off-key",
         "hoopla", "genuine", "ordinary", "idols", "idol", "firefighter", "paramedic", "EMT",
         "nurse", "nurses", "shelter", "shelters", "volunteer", "volunteers", "mail carrier",
         "crossing guard", "celebrity", "celebrities", "charity", "missionary", "cop", "beat",
         "salute", "dedication", "worship", "worshiping", "humble", "perseverance", "role model",
         "retiree", "retired", "clinic", "neighbourhood", "delivery", "fever"]

OPEN = chr(0x27e6)
CLOSE = chr(0x27e7)

OPEN0 = chr(0x27e6)
CLOSE0 = chr(0x27e7)
for key in ("A", "B"):
    for para in D["scripts"][key]["paras"]:
        for i, (en, zh) in enumerate(para["sents"]):
            para["sents"][i] = [en.replace(OPEN0, "").replace(CLOSE0, ""), zh]

for key in ("A", "B"):
    done = set()
    for para in D["scripts"][key]["paras"]:
        for i, (en, zh) in enumerate(para["sents"]):
            if OPEN in en:
                continue
            for ph in ORDER:
                if ph in done:
                    continue
                pat = re.compile(r"(?<![A-Za-z])" + re.escape(ph) + r"(?![A-Za-z])")
                m = pat.search(en)
                if not m:
                    continue
                en = en[:m.start()] + OPEN + m.group(0) + CLOSE + en[m.end():]
                para["sents"][i] = [en, zh]
                done.add(ph)
    print(key, "marked", len(done), sorted(done))

io.open(P, "w", encoding="utf-8").write(json.dumps(D, ensure_ascii=False, indent=1))
print("saved", P)
