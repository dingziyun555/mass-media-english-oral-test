# -*- coding: utf-8 -*-
import io
src = io.open('work/data_int.py', encoding='utf-8').read()
lines = [
 'SLOTS = [',
 ' (\'open\',    \'A 开场：Let’s begin with the ___ question: ___?\', False),',
 ' (\'sure\',    \'B：Sure. According to the article, the answer has three parts. Let me take them one by one.\', True),',
 ' (\'go\',      \'A：Please go on.\', True),',
 ' (\'p1\',      \'B：The first point is that ___\', False),',
 ' (\'p2\',      \'B：The second point is that ___\', False),',
 ' (\'p3\',      \'B：The third point is that ___\', False),',
 ' (\'quote\',   \'B：Let me quote the textbook: ___\', False),',
 ' (\'exq\',     \'A：Could you give an example?\', True),',
 ' (\'exb\',     \'B：Let me give you one concrete example.\', True),',
 ' (\'excon\',   \'B：___（本篇的例子）\', False),',
 ' (\'opq\',     \'A：And what do you think?\', True),',
 ' (\'opb\',     \'B：In my opinion, media always follow what people really need.\', True),',
 ' (\'opcon\',   \'B：And that is why ___\', False),',
 ' (\'tipq\',    \'A：One more thing - any tip for us students?\', True),',
 ' (\'tipb\',    \'B：Yes. Keep the three points in your head and use one clear example. That is enough for three minutes.\', True),',
 ' (\'sumq\',    \'A：So, in short, what is the answer?\', True),',
 ' (\'sumb\',    \'B：So the short answer is: ___\', False),',
 ' (\'link\',    \'A：___（串到另一个话题）\', False),',
 ' (\'final\',   \'B：Exactly. And that is the thread running through the whole book: media follows people’s real needs, and the honest ones last longer.\', True),',
 ' (\'end\',     \'A：Thank you. That’s very clear.\', True),',
]',
]
new_slots = chr(10).join(lines)
start = src.index('SLOTS = [')
end = src.index(']', src.index('(\'end\'')) + 1
src = src[:start] + new_slots + src[end:]
io.open('work/data_int.py', 'w', encoding='utf-8').write(src)
print('slots updated')
