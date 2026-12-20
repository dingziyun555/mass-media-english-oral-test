# -*- coding: utf-8 -*-
"""给速览区起头句/收尾句 + 备用句也加整句音标"""
import io, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprint_tail.html')
s = io.open(p, encoding='utf-8').read()
if 'IPA-SENT2' in s:
    print('already patched'); raise SystemExit

# 起头句
old1 = """    open.appendChild(h('div','slot-zh', esc(t.openZh)));"""
assert old1 in s
new1 = """    open.appendChild(h('div','slot-zh', esc(t.openZh)));
    var openIpa = makeIpaRow(t.openPlain);            // IPA-SENT2
    if(openIpa) open.appendChild(openIpa);"""
s = s.replace(old1, new1, 1)

# 收尾句
old2 = """    end.appendChild(h('div','slot-zh', esc(t.endZh)));"""
assert old2 in s
new2 = """    end.appendChild(h('div','slot-zh', esc(t.endZh)));
    var endIpa = makeIpaRow(t.endPlain);              // IPA-SENT2
    if(endIpa) end.appendChild(endIpa);"""
s = s.replace(old2, new2, 1)

# 备用句
old3 = """        bi2.appendChild(h('div','slot-zh', esc(b.zh)));"""
assert old3 in s
new3 = """        bi2.appendChild(h('div','slot-zh', esc(b.zh)));
        var bIpa = makeIpaRow(b.plain);              // IPA-SENT2
        if(bIpa) bi2.appendChild(bIpa);"""
s = s.replace(old3, new3, 1)

io.open(p, 'w', encoding='utf-8').write(s)
print('js2 patched')
