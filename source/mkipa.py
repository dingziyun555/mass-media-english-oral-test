# -*- coding: utf-8 -*-
"""合成句级 IPA：人工校订优先 + espeak(en-GB-x-rp) 补全 + 英式后处理"""
import sys, os, re, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data_int as I
import backup_lines as BK
from weak_forms import WEAK

WORK = os.path.dirname(os.path.abspath(__file__))
ESPW = os.path.join(WORK, 'espw')
LIB = '/Users/mac/Library/Python/3.9/lib/python/site-packages/espeakng_loader'
VOICE = 'en-GB-x-rp'
WORD_RE = re.compile(r"[A-Za-z][A-Za-z'\u2019-]*")

# ---------- 人工校订音标（页面已有的 71 词，英式词典体例）----------
MANUAL = {}
for d in I.DIALOGUES:
    for w, ipa, zh in d['words']:
        if ' ' not in w:
            MANUAL.setdefault(w.lower(), ipa.strip('/'))
for w, (ipa, zh) in BK.EXTRA_WORDS.items():
    if ' ' not in w:
        MANUAL.setdefault(w.lower(), ipa.strip('/'))

# ---------- 收集 ----------
sents = []
for d in I.DIALOGUES:
    for s, t in d['lines']:
        sents.append(t)
for n, dd in BK.BACKUP.items():
    for k, v in dd.items():
        sents.append(v['en'])
uniq = sorted(set(sents))

def plain(t):
    t = t.replace('\u27e6', '').replace('\u27e7', '')
    t = t.replace('\u201c', '').replace('\u201d', '').replace('"', '')
    t = t.replace('\u2019', "'")
    return t

words = set()
for s in uniq:
    for w in WORD_RE.findall(plain(s)):
        words.add(w.lower())

# ---------- espeak 逐词 ----------
inp = '\n'.join(sorted(words)) + '\n'
r = subprocess.run([ESPW, LIB, VOICE], input=inp.encode('utf-8'),
                   stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
ESP = {}
for ln in r.stdout.decode('utf-8').split('\n'):
    p = ln.split('\t')
    if len(p) == 2:
        ESP[p[0].strip().lower()] = p[1].strip()

# ---------- 英式后处理 ----------
VOWELS = set('ɑæʌəɛɜɪiɒɔʊueoay')

def move_stress(ipa):
    """把重音符号移到音节起点（英式词典体例：ˈ 置于音节起点而非重读元音前）

    espeak 孤立词输出把 ˈ 放在重读元音前（bɪɡˈɪn / ˈɒn），
    英式词典惯例放在音节起点（ˈbɪɡɪn / ˈɒn）。
    做法：定位 ˈ 后面的重读元音，再往前吞掉属于该音节的辅音簇，
    若再往前遇到元音就停（不跨音节）。
    """
    n = len(ipa)
    out = []
    i = 0
    while i < n:
        ch = ipa[i]
        if ch not in ('\u02c8', '\u02cc'):
            out.append(ch)
            i += 1
            continue
        mark = ch
        # 找 ˈ/ˌ 后面的第一个元音 = 重读元音
        k = i + 1
        while k < n and ipa[k] not in VOWELS:
            k += 1
        if k >= n:
            out.append(mark)
            i += 1
            continue
        # out 尾部到重读元音之前 = 辅音簇（该音节 onset）
        j = len(out)
        while j > 0 and out[j-1] not in VOWELS:
            j -= 1
        # j == len(out) 表示 ˈ 后紧跟元音，ˈ 已贴音节起点
        # j < len(out) 表示存在辅音簇，需要把 ˈ 前移到簇首
        if j == len(out):
            out.append(mark)
        else:
            out = out[:j] + [mark] + out[j:]
        i += 1
    return ''.join(out)

def fix(ipa):
    if not ipa:
        return ipa
    s = ipa.replace('\u0250', '\u0259')   # ɐ -> ə
    s = s.replace('\u025b', 'e')          # ɛ -> e (RP)
    s = s.replace('\u0279', 'r')          # ɹ -> r (英式)
    # 去掉孤立词模式的多余次重音，只留第一个重音标记
    seen = False
    res = []
    for ch in s:
        if ch == '\u02c8':
            if seen:
                continue
            seen = True
        elif ch == '\u02cc':
            continue
        res.append(ch)
    s = ''.join(res)
    return move_stress(s)

# ---------- 合成词级音标：人工优先 ----------
WIPA = {}
for w in words:
    if w in MANUAL:
        WIPA[w] = MANUAL[w]
    elif w in WEAK:
        WIPA[w] = WEAK[w]
    else:
        WIPA[w] = fix(ESP.get(w, ''))

# ---------- 句级 ----------
def sent_ipa(text):
    parts = []
    for w in WORD_RE.findall(plain(text)):
        v = WIPA.get(w.lower())
        if v:
            parts.append(v)
    return ' '.join(parts)

SIPA = {s: sent_ipa(s) for s in uniq}

json.dump({'word': WIPA, 'sent': SIPA, 'manual': MANUAL},
          open(os.path.join(WORK, 'ipa_data.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('words', len(WIPA), 'sents', len(SIPA), 'empty', sum(1 for v in SIPA.values() if not v))
print('空音标:', [w for w, v in WIPA.items() if not v])
