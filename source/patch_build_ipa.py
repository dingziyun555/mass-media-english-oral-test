# -*- coding: utf-8 -*-
"""给 build_sprint.py 注入 IPA 数据 + 每句 plain 文本"""
import io, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_sprint.py')
s = io.open(p, encoding='utf-8').read()
if 'IPA-SENT' in s:
    print('already patched'); raise SystemExit

# 1) 载入音标数据
old = 'import build_common as B'
assert old in s
new = 'import build_common as B\nimport json as _json\n_IPA = _json.load(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ipa_data.json"), encoding="utf-8"))'
s = s.replace(old, new, 1)

# 2) 每句加 plain
old2 = '"lines": [{"spk": s, "en": line_html(t), "w": wc_of(t), "cum": cum[i]}'
assert old2 in s
new2 = '"lines": [{"spk": s, "en": line_html(t), "plain": B.plain(t), "w": wc_of(t), "cum": cum[i]}'
s = s.replace(old2, new2, 1)

# 3) payload 里加 ipa 表
old3 = '''    "rounds": ROUNDS,
    "rescue": F.RESCUE,
}'''
assert old3 in s
new3 = '''    "rounds": ROUNDS,
    "rescue": F.RESCUE,
    "ipa": {"__w": _IPA["word"], **{
        k: v for k, v in _IPA["sent"].items()}},
}'''
s = s.replace(old3, new3, 1)

# 4) 骨架 slots 的 plain 已有，但音标 key 要用 plain 原文；补一句映射
old4 = 'payload = {'
assert old4 in s
new4 = '''# IPA-SENT: 把音标 key 统一成 plain 文本（去掉标记与中文引号）
def _ipa_key(t):
    t = t.replace("\u27e6", "").replace("\u27e7", "")
    t = t.replace("\u201c", "").replace("\u201d", "").replace('"', "")
    t = t.replace("\u2019", "'")
    return t.strip()

_SENT_IPA = {}
for _t, _ipa in _IPA["sent"].items():
    _SENT_IPA[_ipa_key(_t)] = _ipa

payload = {'''
s = s.replace(old4, new4, 1)

# 5) 把 _SENT_IPA 接进 payload
old5 = '"ipa": {"__w": _IPA["word"], **{\n        k: v for k, v in _IPA["sent"].items()}},'
assert old5 in s
new5 = '"ipa": {"__w": _IPA["word"], **_SENT_IPA},'
s = s.replace(old5, new5, 1)

io.open(p, 'w', encoding='utf-8').write(s)
print('build patched')
