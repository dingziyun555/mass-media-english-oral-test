# -*- coding: utf-8 -*-
import sys, os, io, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data_int as I
import data_flow as F
import backup_lines as BK
import build_common as B
import json as _json
import os as _os
_SCRIPT_DIR = _os.path.dirname(_os.path.abspath(__file__))
WORK_DIR = _SCRIPT_DIR
OUT_DIR = _os.path.dirname(_SCRIPT_DIR)
_IPA = _json.load(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ipa_data.json"), encoding="utf-8"))

WORK = WORK_DIR
OUT = OUT_DIR
NL = chr(10)

WORDMAP = {}
for d in I.DIALOGUES:
    for w, ipa, zh in d["words"]:
        WORDMAP.setdefault(w.lower(), (w, ipa, zh))
for _w, (_ipa, _zh) in BK.EXTRA_WORDS.items():
    WORDMAP.setdefault(_w.lower(), (_w, _ipa, _zh))

def ipa_of(word):
    e = WORDMAP.get(word.lower())
    return e[1] if e else ""

def line_html(text):
    out = []
    for kind, val in B.split_marks(text):
        if kind == "t":
            out.append(val.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
        else:
            ipa = ipa_of(val)
            out.append("<b class='w'>" + val + "</b>" + ("<span class='ipa'> " + ipa + "</span>" if ipa else ""))
    return "".join(out)

ZH = {
 1: {
  "openZh": "咱们从第一单元的问题开始：麦克卢汉说媒介即讯息，你用自己的话怎么理解？",
  "endZh": "简短答案：媒介即讯息，因为媒介的形式决定了人们接收信息、思考信息的方式。",
  "keys": [("form > content", "形式比内容更重要"), ("print: linear & sequential", "印刷：线性、顺序思维"),
           ("TV: global village", "电视：全球村"), ("user = media", "用户自己就是媒体")],
  "example": "同一则新闻，报纸里事实先、分析后；短视频里画面先、字只是字幕。"
 },
 2: {
  "openZh": "第二单元：报纸靠什么维持固定的忠实读者？",
  "endZh": "简短答案：报纸靠日常特稿和广告市场留住读者，读者本身就是产品。",
  "keys": [("editor: printed diary of the home town", "编辑：家乡的印刷日记"), ("readers: 2 kinds + stereotypes", "读者：两类人 + 刻板印象"),
           ("advertisers: market", "广告主：市场就是这群读者"), ("law gives readers no right", "读者在法律上没有投诉权")],
  "example": "大城市里地方日报可能有两倍于综合报的量，还按行业、宗教、民族出专刊。"
 },
 3: {
  "openZh": "第四单元：传统广播应该怎么与新媒体融合？课文的这些想法今天做得怎么样？",
  "endZh": "简短答案：拥抱融合、主题清楚、留住真人声音、让用户自己生产内容。",
  "keys": [("3 solutions: converge / thematic / live voice", "三个办法：融合、专题化、保留真人声音"),
           ("user = producer", "用户变成生产者"), ("interruptive ads die", "硬插广告要消失"),
           ("local + global", "既做本地也做全球")],
  "example": "小宇宙、喜马拉雅、网易云音乐、荔枝FM 的本地化节目；很多主播都是从普通用户做起来的。"
 },
 4: {
  "openZh": "第五单元：电视行业的造假该怪谁？从业者在这种环境里怎么守住职业伦理？",
  "endZh": "简短答案：怪行业文化、训练员工、规则要真、观众问三个问题。",
  "keys": [("blame the culture, not the juniors", "怪的是行业文化，不是新人"), ("3 reasons", "三个原因：临时化、买方需求、收视压力"),
           ("4 ways to stay ethical", "四种做法：培训、标注、责任到人、规则与监管"), ("viewers ask 3 questions", "观众问：谁做的、谁付钱、漏了什么")],
  "example": "纪实肥皂剧给一家人加冲突和完美结局；「真实故事」系列请演员扮演当事人。"
 },
 5: {
  "openZh": "第六单元：按课文，什么造就一位成功的编剧？请举例说明。",
  "endZh": "简短答案：写你熟悉的东西，多写，让作品的质量自己浮上来。",
  "keys": [("script > structure", "剧本比结构更重要"), ("write what you know", "写你熟悉的生活"),
           ("2 myths", "两个误区：追潮流、必须出名"), ("agents: many ways", "经纪人有很多条路")],
  "example": "《寻梦环游记》靠墨西哥文化与家庭故事；《我不是药神》来自导演见过的真实病人。"
 },
 6: {
  "openZh": "最后一题：科技公司开发新技术时，怎么从科幻小说里获得灵感？",
  "endZh": "简短答案：早点读未来报告，采纳好点子，也记住那些警告。",
  "keys": [("future report", "科幻 = 未来报告"), ("video phone / touch screen / voice / VR", "视频电话、触屏、语音、VR"),
           ("1984 & Brave New World", "反面警告：监控、药物、隐私"), ("三体 · 流浪地球", "刘慈欣与《流浪地球》")],
  "example": "《2001太空漫游》里的视频电话，AT&T 1960 年代真造过；HAL 9000 是 Siri、小爱同学、Alexa 的亲戚。"
 },
}

SLOT_ZH = {
 "open": "A：报出单元 + 抛出问题（每篇第一句，5 秒内必须说）",
 "sure": "B：好的，答案分三部分，我一条一条说",
 "go": "A：请继续",
 "p1": "B：第一点是……（后面接本篇第一点）",
 "p2": "B：第二点是……（后面接本篇第二点）",
 "p3": "B：第三点是……（后面接本篇第三点）",
 "quote": "B：引用课文：……（后面接本篇的课文金句）",
 "exq": "A：能给个例子吗？",
 "exb": "B：给你一个具体例子。",
 "excon": "B：（本篇那个具体例子，全篇最好记）",
 "opq": "A：你怎么看？",
 "opb": "B：我认为，媒体总是跟着人们真实需要走。",
 "opcon": "B：所以……（本篇的点题句）",
 "tipq": "A：还有别的建议给我们学生吗？",
 "tipb": "B：记住三个点 + 一个例子，三分钟就够。",
 "sumq": "A：简短总结一下？",
 "sumb": "B：简短答案是……（本篇的一句话结论）",
 "link": "A：注意和另一个话题的联系……（本篇的串场句）",
 "final": "B：这正是全书的主线：媒体跟着人的真实需要走，诚实的内容活得更久。",
 "end": "A：谢谢，讲得很清楚。",
}

ROUNDS = [
 {"no":1,"title":"读音关：先把 6 个起头句读顺","start":0,"end":15,"min":15,
  "do":["跟读 6 个起头句，每个 3 遍，只求嘴顺不求快","读 11 句死记的固定句：sure / go / exq / exb / opq / opb / tipq / tipb / sumq / final / end","卡住的词当场记在发音表里，点 ★ 标红"],
  "gate":"6 个起头句都能不看稿说出来，且不卡超过 1 秒。",
  "fix":"别背整段，先死磕 6 个起头句；起头句说不出来，考场第一句就废。"},
 {"no":2,"title":"骨架关①：只背 20 个位置","start":15,"end":45,"min":30,
  "do":["只看「20 句骨架」表，每句读 3 遍：11 句死记背到一字不差","9 个换内容的位置只背句头和空（…that ___ / So the short answer is: ___）","合上网页默背一遍：给一个位置编号，你说出该位置的话"],
  "gate":"11 句死记一字不差；9 个句头能接出内容位。",
  "fix":"背不住就放慢：把 20 个位置分成 4 组，每组 5 个，一组一组过，别从头到尾刷。"},
 {"no":3,"title":"休息 + 发音攻坚（15 分钟）","start":45,"end":60,"min":15,
  "do":["离开屏幕，喝口水，站起来活动 2 分钟","回发音表：只练标红的卡壳词，每词朗读 2 遍 + 跟读 2 遍","难词读准：McLuhan、docu-soap、narrative arc、screenwriter、surveillance、privacy、stereotype、niche"],
  "gate":"标红的词全部能开口读出，发音表里被跟读 ≥2 次。",
  "fix":"一个词读 5 遍还没顺，就先跳过，最后一轮再来；不要在一两个词上耗掉 10 分钟。"},
 {"no":4,"title":"六题骨架：每题 7 分钟（45 分钟）","start":60,"end":105,"min":45,
  "do":["按六张话题卡，一题一题来：起头句 → 4 个关键词 → 1 个例子 → 收尾句","每题限时 7 分钟：3 分钟讲内容 + 2 分钟回看漏了什么 + 2 分钟重讲一遍","两人对练最好：A 抽题、B 讲，然后交换"],
  "gate":"六题都能按「起头句—关键词—例子—收尾句」讲完，不看稿。",
  "fix":"某题讲不顺，就只把这一题的 3 个点重讲 2 遍，然后过下一题，别停下来死磕。"},
 {"no":5,"title":"休息 + 专名攻坚（15 分钟）","start":105,"end":120,"min":15,
  "do":["休息 3 分钟","专名专项：Coco、Interstellar、《我不是药神》、《三体》、《流浪地球》","加练本轮最容易忘的 3 个关键词，再复述一次那一题"],
  "gate":"专名不卡壳；最弱的 3 个关键词能脱口而出。",
  "fix":"专名不会读就换成描述：「一部关于墨西哥家庭和亡灵节的动画」，别硬背发音。"},
 {"no":6,"title":"脱稿实战：3 分钟一题（45 分钟）","start":120,"end":165,"min":45,
  "do":["用上面的「抽题自测」抽题，手机录音，每题 3 分钟讲完","回放只听三件事：有没有说满 2 分半、关键词齐不齐、哪里卡了 3 秒以上","卡住的那题当场重讲一遍，用「救场句」救回来"],
  "gate":"六题各录一遍，每条都 ≥2 分半、且卡顿不超过 1 次。",
  "fix":"卡住时先说救场句（Let me give you one concrete example…）再接例子，考官不会因为你停顿扣分。"},
 {"no":7,"title":"速查卡收尾（15 分钟）","start":165,"end":180,"min":15,
  "do":["只看「考前 3 分钟速查卡」：20 句骨架过一遍","六句死记（sure / opb / tipb / final 等）再读 2 遍","把仍然不熟的句子圈出来，最后 3 分钟只念圈出来的"],
  "gate":"20 句骨架闭眼能过；6 个起头句随时能说。",
  "fix":"最后 15 分钟不要学新内容，只做减法：把不熟的句子删掉，用「关键词 + 一个例子」保底。"},
]

slots = []
for i, (key, label, shared) in enumerate(I.SLOTS, 1):
    spk = "A" if label.startswith("A") else "B"
    body = label.split("：", 1)[1] if "：" in label else label
    plain = body.strip()
    slots.append({"i": i, "key": key, "spk": spk, "plain": plain,
                  "en": line_html(body.strip()) if shared else body.strip(),
                  "zh": SLOT_ZH.get(key, ""), "fixed": shared})

GROUPS = [("\u8d77\u5934\u53e5+\u627f\u63a5", [0,1,2]), ("\u4e09\u4e2a\u8981\u70b9", [3,4,5]),
          ("\u8bfe\u6587\u5f15\u7528", [6]), ("\u5177\u4f53\u4f8b\u5b50", [7,8,9]),
          ("\u89c2\u70b9+\u5efa\u8bae", [10,11,12,13,14]), ("\u603b\u7ed3+\u4e32\u573a\u6536\u5c3e", [15,16,17,18,19])]
CORE_IDX = [0,1,3,4,5,9,11,16]

def wc_of(t):
    return len(B.plain(t).split())

topics = []
for d in I.DIALOGUES:
    lines = d["lines"]
    open_line = lines[0][1]
    end_line = lines[16][1]
    zh = ZH[d["no"]]
    cum = []
    c = 0
    for s, t in lines:
        c += wc_of(t)
        cum.append(c)
    total = cum[-1]
    wa = sum(wc_of(t) for s, t in lines if s == "A")
    wb = sum(wc_of(t) for s, t in lines if s == "B")
    core = sum(wc_of(lines[i][1]) for i in CORE_IDX)
    bk = BK.BACKUP.get(d["no"], {})
    backup = []
    bw = 0
    for bkey in ("b1", "b2"):
        it = bk.get(bkey)
        if not it:
            continue
        bw += wc_of(it["en"])
        backup.append({"when": it["insert"], "en": line_html(it["en"]),
                       "plain": B.plain(it["en"]), "zh": it["zh"], "w": wc_of(it["en"])})
    blocks = []
    for gname, idxs in GROUPS:
        blocks.append([gname, sum(wc_of(lines[i][1]) for i in idxs)])
    blocks.append(["备用句（可选）", bw])
    total_full = total + bw
    mark = next((i + 1 for i, v in enumerate(cum) if v >= 360), None)
    topics.append({
        "no": d["no"], "unit": d["unit"], "en": d["en"], "zh": d["zh"],
        "question": d["question"],
        "open": line_html(open_line), "openPlain": B.plain(open_line), "openZh": zh["openZh"],
        "end": line_html(end_line), "endPlain": B.plain(end_line), "endZh": zh["endZh"],
        "keys": [{"k": k, "zh": z} for k, z in zh["keys"]],
        "example": zh["example"],
        "lines": [{"spk": s, "en": line_html(t), "plain": B.plain(t), "w": wc_of(t), "cum": cum[i]}
                  for i, (s, t) in enumerate(lines)],
        "backup": backup,
        "timing": {
            "total": total, "a": wa, "b": wb, "core": core, "bw": bw,
            "totalFull": total_full,
            "m130": round(total_full / 130.0, 1), "m120": round(total_full / 120.0, 1),
            "m110": round(total_full / 110.0, 1), "m100": round(total_full / 100.0, 1),
            "baseM": round(total / 130.0, 1),
            "coreM": round(core / 120.0, 1),
            "corePlusM": round((core + bw) / 120.0, 1),
            "bplus": round(bw / 120.0 * 60),
            "blocks": blocks, "mark": mark, "markW": cum[mark - 1] if mark else None,
            "cum": cum,
        },
    })

seen = {}
for d in I.DIALOGUES:
    for w, ipa, z in d["words"]:
        e = seen.setdefault(w.lower(), {"w": w, "ipa": ipa, "zh": z, "topics": []})
        if d["no"] not in e["topics"]:
            e["topics"].append(d["no"])
words = list(seen.values())
for _w, (_ipa, _zh) in BK.EXTRA_WORDS.items():
    if _w.lower() not in seen:
        words.append({"w": _w, "ipa": _ipa, "zh": _zh, "topics": BK.EXTRA_TOPICS.get(_w, [])})

shared_idx = [i for i, (k, lab, sh) in enumerate(I.SLOTS) if sh]
samehead_idx = [i for i, (k, lab, sh) in enumerate(I.SLOTS) if (not sh) and k in ("p1", "p2", "p3", "sumb")]

# IPA-SENT: 把音标 key 统一成 plain 文本（去掉标记与中文引号）
def _ipa_key(t):
    t = t.replace("⟦", "").replace("⟧", "")
    t = t.replace("“", "").replace("”", "").replace('"', "")
    t = t.replace("’", "'")
    return t.strip()

_SENT_IPA = {}
for _t, _ipa in _IPA["sent"].items():
    _SENT_IPA[_ipa_key(_t)] = _ipa

payload = {
    "slots": slots,
    "sharedIdx": shared_idx,
    "sameheadIdx": samehead_idx,
    "topics": topics,
    "words": words,
    "rounds": ROUNDS,
    "rescue": F.RESCUE,
    "ipa": {"__w": _IPA["word"], **_SENT_IPA},
}

head = io.open(os.path.join(WORK, "sprint_head.html"), encoding="utf-8").read()
tail = io.open(os.path.join(WORK, "sprint_tail.html"), encoding="utf-8").read()
html = head.replace("__DATA__", json.dumps(payload, ensure_ascii=False)) + tail + "\n</script>\n</body>\n</html>\n"
outp = os.path.join(OUT, "口语期末 · 3 小时背诵冲刺.html")
io.open(outp, "w", encoding="utf-8").write(html)
print("written", outp, len(html), "chars")
print("slots", len(slots), "topics", len(topics), "words", len(words))
