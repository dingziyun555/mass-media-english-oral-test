# -*- coding: utf-8 -*-
"""用 espeak-ng (en-GB-x-rp) 生成整句英式 IPA，并写回 work/ipa_data.json"""
import sys, os, re, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data_int as I
import backup_lines as BK

ESP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'espw')
ESPW = '/Users/mac/Library/Python/3.9/lib/python/site-packages/espeakng_loader'
VOICE = 'en-GB-x-rp'

# 收集所有句子
sents = []
for d in I.DIALOGUES:
    for s, t in d['lines']:
        sents.append(t)
for n, dd in BK.BACKUP.items():
    for k, v in dd.items():
        sents.append(v['en'])
uniq = sorted(set(sents))

# 收集单词
WORD_RE = re.compile(r"[A-Za-z][A-Za-z'\u2019-]*")
words = set()
for s in uniq:
    plain = s.replace('\u27e6', '').replace('\u27e7', '')
    for w in WORD_RE.findall(plain):
        words.add(w.lower())
wordlist = sorted(words)

# 批量喂给 espw
inp = '\n'.join(wordlist) + '\n'
res = subprocess.run([ESP, ESPW, VOICE], input=inp.encode('utf-8'),
                     stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
WIPA = {}
for line in res.stdout.decode('utf-8').split('\n'):
    if not line.strip():
        continue
    parts = line.split('\t')
    if len(parts) == 2:
        WIPA[parts[0].strip().lower()] = parts[1].strip()

# 整句音标：把单词音标按原顺序拼起来
def sentence_ipa(text):
    plain = text.replace('\u27e6', '').replace('\u27e7', '')
    out = []
    for w in WORD_RE.findall(plain):
        ipa = WIPA.get(w.lower())
        if ipa:
            out.append(ipa)
    return ' '.join(out)

# 特殊：整句跑一次，取句级节奏音标（更自然，含连读）
sent_ipa = {}
for s in uniq:
    sent_ipa[s] = sentence_ipa(s)

out = {'word': WIPA, 'sent': sent_ipa}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ipa_data.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print('words ipa:', len(WIPA), 'sent ipa:', len(sent_ipa))
miss = [w for w in wordlist if w not in WIPA]
print('missing words:', miss[:20])
for s in uniq[:3]:
    print('---')
    print(s[:100])
    print(sent_ipa[s][:200])
