# -*- coding: utf-8 -*-
"""给 sprint_head.html 注入音标相关 CSS"""
import io, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprint_head.html')
s = io.open(p, encoding='utf-8').read()
if 'IPA-SENT' in s:
    print('already patched'); raise SystemExit

anchor = ".ipa{font-family:ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace;font-size:11.5px;color:#0f766e;white-space:nowrap}\n"
assert anchor in s, 'anchor not found'

add = anchor + """
/* IPA-SENT: 整句音标 + 朗读 */
.ipa-sent{font-family:ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace;font-size:11px;color:#0f766e;opacity:.92;line-height:1.5;margin-top:2px;word-spacing:.15em;letter-spacing:.01em}
.ln-ipa{display:flex;align-items:flex-start;gap:8px;margin-top:3px}
.ln-ipa .ipa-sent{flex:1;min-width:0}
.icon.mini{width:20px;height:20px;padding:2px;flex:0 0 auto;margin-top:1px}
.icon.mini svg{width:14px;height:14px}
.spoken{color:var(--accent)}
body[data-ipa="off"] .ln-ipa{display:none}
.tip-ipa{font-size:11.5px;color:var(--muted)}
"""
s = s.replace(anchor, add, 1)

# viewbar 里加一个音标开关按钮
old_vb = '<button class="vb" data-view="own">只看 9 句本篇</button>'
assert old_vb in s
new_vb = old_vb + '\n      <button class="vb" id="btnIpa" title="显示/隐藏整句音标">整句音标</button>'
s = s.replace(old_vb, new_vb, 1)

io.open(p, 'w', encoding='utf-8').write(s)
print('css patched')
