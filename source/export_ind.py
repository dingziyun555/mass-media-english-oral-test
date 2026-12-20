# -*- coding: utf-8 -*-
import io, shutil
pairs = [('work/voice_v1.txt', 'Assignment 1 - Student A script (甲·完整版).txt'),
         ('work/voice_vb2.txt', 'Assignment 1 - Student B script (乙·倒叙版).txt')]
pairs[1] = ('work/voice_v2b.txt', pairs[1][1])
for src, dst in pairs:
    t = io.open(src, encoding='utf-8').read()
    lines = [l.rstrip() for l in t.split(chr(10)) if l.strip()]
    io.open(dst, 'w', encoding='utf-8').write(chr(10).join(lines) + chr(10))
    print(dst, len(' '.join(lines).split()), 'words')
shutil.copy('Assignment-1-Odyssey-of-a-New-Writer-Version1-Full.mp3',
            'Assignment-1-Odyssey-of-a-New-Writer-Version1-StudentA.mp3')
print('copied StudentA mp3')