# -*- coding: utf-8 -*-
import io, sys, pprint
sys.path.insert(0, 'work')
import data_int as I

EX = 'Let me give you one concrete example. '
OP = 'In my opinion, media always follow what people really need - and '

out = []
for d in I.DIALOGUES:
    new = []
    for spk, text in d['lines']:
        text = text.replace('the the words', 'the words')
        if text.startswith(EX):
            new.append((spk, 'Let me give you one concrete example.'))
            new.append((spk, text[len(EX):]))
        elif text.startswith(OP):
            new.append((spk, 'In my opinion, media always follow what people really need.'))
            new.append((spk, 'And that is why ' + text[len(OP):]))
        else:
            new.append((spk, text))
    d['lines'] = new
    out.append(d)

src = ['# -*- coding: utf-8 -*-', '# 整合稿 v2：六篇共用同一套 20 句骨架，11 句一字不差地重复，篇篇互相引用', '']
src.append('SLOTS = [')
for name, desc, shared in I.SLOTS:
    src.append(' (%r, %r, %r),' % (name, desc, shared))
src.append(']')
src.append('')
src.append('DIALOGUES = ' + pprint.pformat(out, width=110, sort_dicts=False))
io.open('work/data_int.py', 'w', encoding='utf-8').write('\n'.join(src) + '\n')
print('rewritten')
