# -*- coding: utf-8 -*-
import json, re, subprocess
cands = ["English_Trustworthy_Man", "English_Graceful_lady", "English_Diligent_Man",
         "English_Gentle-voiced_man", "English_Aussie_Bloke", "English_Whispering_girl",
         "Chinese (Mandarin)_Gentle_Youth"]
text = "Good morning, everyone. According to the essay, how did the writer find her agents?"
for v in cands:
    args = {"text": text, "voice_id": v}
    open("work/one_args.json", "w").write(json.dumps(args, ensure_ascii=False))
    r = subprocess.run(["mcode-tools", "connector", "call", "connector__matrix__synthesize_speech",
                        "--args-file", "work/one_args.json"], capture_output=True, text=True)
    raw = r.stdout + r.stderr
    m = re.search(r"\{.*\}", raw, re.S)
    ok = False
    msg = ""
    nid = ""
    if m:
        d = json.loads(m.group(0))
        msg = str(d.get("message", ""))[:90]
        if d.get("node_id"):
            ok = True; nid = d["node_id"]
        else:
            nid = str(d.get("code", ""))
    print(("OK  " if ok else "FAIL"), v, "|", msg)
