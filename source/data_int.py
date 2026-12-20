# -*- coding: utf-8 -*-
# 整合稿 v2：六篇共用同一套 20 句骨架，11 句一字不差地重复，篇篇互相引用

SLOTS = [
 ("open",    "A 开场：Let's begin with the ___ question: ___?", False),
 ('sure',    'B：Sure. According to the article, the answer has three parts. Let me take them one by one.', True),
 ('go',      'A：Please go on.', True),
 ('p1',      'B：The first point is that ___', False),
 ('p2',      'B：The second point is that ___', False),
 ('p3',      'B：The third point is that ___', False),
 ('quote',   'B：Let me quote the textbook: ___', False),
 ('exq',     'A：Could you give an example?', True),
 ('exb',     'B：Let me give you one concrete example.', True),
 ('excon',   'B：___（本篇的例子）', False),
 ('opq',     'A：And what do you think?', True),
 ('opb',     'B：In my opinion, media always follow what people really need.', True),
 ('opcon',   'B：And that is why ___', False),
 ('tipq',    'A：One more thing - any tip for us students?', True),
 ('tipb',    'B：Yes. Keep the three points in your head and use one clear example. That is enough for three minutes.', True),
 ('sumq',    'A：So, in short, what is the answer?', True),
 ('sumb',    'B：So the short answer is: ___', False),
 ('link',    'A：___（串到另一个话题）', False),
 ("final",   "B：Exactly. And that is the thread running through the whole book: media follows people's real needs, and the honest ones last longer.", True),
 ("end",     "A：Thank you. That's very clear.", True),
]


DIALOGUES = [{'no': 1,
  'unit': 'Unit 1',
  'en': 'Mass Media and Information Age',
  'zh': '媒介即讯息（the medium is the message）',
  'question': 'According to the article, how do you understand the concept - the medium is the message? '
              'Explain it in your own words.',
  'key_points': ['McLuhan: the form of a medium matters more than its content; media change our habits of '
                 'perception.',
                 'Print: linear, sequential thinking; separation of thought and feeling; specialization.',
                 'Television: picture, sound and movement together; more participatory; a global village.',
                 'Content is like the meat the burglar carries to distract the watchdog of the mind.',
                 'Today the phone is the medium, and the user has become the media.'],
  'lines': [('A',
             "Let's begin with the Unit 1 question: what does McLuhan mean by “the medium is the message”?"),
            ('B',
             'Sure. According to the ⟦article⟧, the answer has three parts. Let me take them one by one.'),
            ('A', 'Please go on.'),
            ('B',
             'The first point is that the form of a ⟦medium⟧ matters more than its ⟦content⟧. The medium '
             'itself changes the way we think and feel. McLuhan compares the content to “the juicy piece of '
             'meat carried by the ⟦burglar⟧ to distract the ⟦watchdog⟧ of the mind.”'),
            ('B',
             'The second point is that different media shape thought differently. Print made people think in '
             'a ⟦linear⟧ and ⟦sequential⟧ way, and it pushed work into more ⟦specialization⟧. Television '
             'uses picture, sound and movement together, so it is warmer and more ⟦participatory⟧; McLuhan '
             'even said that TV would bring back a ⟦balance⟧ of our senses and turn the world into a '
             '“⟦global village⟧.”'),
            ('B',
             'The third point is that the ⟦user⟧ is now the media. We watch short videos, we ⟦scroll⟧ and '
             '⟦swipe⟧, and we make the videos and write the posts ourselves. The ⟦audience⟧ of a video '
             'decides in one second whether to stay or to go.'),
            ('B',
             'Let me quote the textbook: “The effects of technology do not occur at the level of opinions or '
             'concepts, but alter sense ratios or patterns of perception steadily and without resistance.”'),
            ('A', 'Could you give an ⟦example⟧?'),
            ('B', 'Let me give you one concrete example.'),
            ('B',
             'The same news in a paper and on TV works in different ways: in the article the fact comes '
             'first and the analysis second, but in the video the picture comes first and the words are only '
             'a subtitle.'),
            ('A', 'And what do you think?'),
            ('B', 'In my opinion, media always follow what people really need.'),
            ('B',
             'And that is why that is why the phone in your hand is more powerful than the newspaper on the '
             'table.'),
            ('A', 'One more thing - any tip for us students?'),
            ('B',
             'Yes. Keep the three points in your head and use one clear example. That is enough for three '
             'minutes.'),
            ('A', 'So, in short, what is the answer?'),
            ('B',
             'So the short answer is: the medium is the message, because the form of a medium shapes how '
             'people receive information and think about it.'),
            ('A',
             'And notice the link with the next topic: a newspaper is also a medium, so its daily features '
             'work on readers in exactly the same way.'),
            ('B',
             "Exactly. And that is the thread running through the whole book: media follows people's real "
             'needs, and the honest ones last longer.'),
            ('A', "Thank you. That's very clear.")],
  'words': [['article', '/ˈɑːtɪkl/', 'n. （课文）文章'],
            ['medium', '/ˈmiːdiəm/', 'n. 媒介；媒体'],
            ['media', '/ˈmiːdiə/', 'n. 媒体；传媒（复数 media）'],
            ['content', '/ˈkɒntent/', 'n. 内容'],
            ['burglar', '/ˈbɜːɡlə(r)/', 'n. 窃贼'],
            ['watchdog', '/ˈwɒtdɒɡ/', 'n. 看门狗'],
            ['linear', '/ˈlɪniə(r)/', 'adj. 线性的；按顺序的'],
            ['sequential', '/sɪˈkwenʃl/', 'adj. 连续的；按顺序的'],
            ['specialization', '/ˌspeʃəlaɪˈzeɪʃn/', 'n. 专业化；分工'],
            ['participatory', '/pɑːˈtɪsɪpeɪtəri/', 'adj. 参与式的；互动的'],
            ['balance', '/ˈbæləns/', 'n. 平衡'],
            ['global village', '/ˈɡləʊbəl ˈvɪlɪdʒ/', 'n. 全球村'],
            ['user', '/ˈjuːzə(r)/', 'n. 用户'],
            ['audience', '/ˈɔːdiəns/', 'n. 观众；听众'],
            ['scroll', '/skrəʊl/', 'v. 滚动屏幕'],
            ['swipe', '/swaɪp/', 'v. 滑动屏幕'],
            ['example', '/ɪɡˈzɑːmpl/', 'n. 例子']]},
 {'no': 2,
  'unit': 'Unit 2',
  'en': 'Newspaper',
  'zh': '报纸如何维持固定的忠实读者',
  'question': 'According to the article, how do newspapers hold constant readers? Please illustrate it in '
              'the perspective of the newspaper editors and of the newspaper readers and, if possible, of '
              'the advertisers.',
  'key_points': ['Editors: the paper lives on advertising, so the editor must hold a group of readers '
                 'together; hard news alone is not enough.',
                 'Editors: features outside general news - society pages, celebrities, crime, sports, '
                 "advice, women's pages, cooking, chess, gardening, comic strips.",
                 'Editors: the paper as the printed diary of the home town; local papers for people whose '
                 'own lives are interesting.',
                 'Readers: ordinary readers have no standing in law and judge news by their own experience '
                 'and stereotypes.',
                 'Readers: people whose own lives are dull live through the glamorous private lives of '
                 'imaginary people.',
                 'Advertisers: they pay for the group of customers the editor has gathered together.'],
  'lines': [('A', "Let's begin with the Unit 2 question: how do newspapers hold constant readers?"),
            ('B',
             'Sure. According to the ⟦article⟧, the answer has three parts. Let me take them one by one.'),
            ('A', 'Please go on.'),
            ('B',
             'The first point is the editor. His business depends on ⟦advertising⟧ money, and the '
             'advertisers only pay if there is a big group of readers. So he must hold readers together, but '
             'hard news is interesting only for a short time; a paper also carries ⟦society pages⟧, stories '
             "about ⟦celebrities⟧, sports, women's pages, cooking and ⟦comic strips⟧. In the article's "
             'words, a newspaper becomes “the printed diary of the home town.”'),
            ('B',
             'The second point is the readers. There are two kinds: some people find their own lives '
             'interesting and want local news about themselves; others find their own lives dull and live a '
             'more exciting life through the ⟦glamorous⟧ private lives of ⟦imaginary⟧ people. And readers '
             'judge the news by their own experience and their own ⟦stereotype⟧, because the law gives an '
             'ordinary reader no right to complain.'),
            ('B',
             'The third point is the advertisers. They pay for exactly this group of customers, so news '
             'gives the paper its name, but the daily features give it its readers and its ⟦market⟧. The '
             '⟦audience⟧ of a paper is a business product before it is a public service.'),
            ('B',
             'Let me quote the textbook: “There are newspapers, even in large cities, edited on the '
             'principle that the readers wish to read about themselves.”'),
            ('A', 'Could you give an ⟦example⟧?'),
            ('B', 'Let me give you one concrete example.'),
            ('B',
             'In big cities there are perhaps twice as many local dailies as general newspapers, and they '
             'are supplemented by special publications for trades, religions and nationalities.'),
            ('A', 'And what do you think?'),
            ('B', 'In my opinion, media always follow what people really need.'),
            ('B',
             'And that is why that is why a paper sells stories about your own street instead of only '
             'distant politics.'),
            ('A', 'One more thing - any tip for us students?'),
            ('B',
             'Yes. Keep the three points in your head and use one clear example. That is enough for three '
             'minutes.'),
            ('A', 'So, in short, what is the answer?'),
            ('B',
             'So the short answer is: newspapers hold their readers with daily features and a market, and '
             'the reader is really the product.'),
            ('A',
             'And notice the link with the first topic: a paper is also a medium, so its form shapes the way '
             'people read, exactly like print and television did.'),
            ('B',
             "Exactly. And that is the thread running through the whole book: media follows people's real "
             'needs, and the honest ones last longer.'),
            ('A', "Thank you. That's very clear.")],
  'words': [['article', '/ˈɑːtɪkl/', 'n. （课文）文章'],
            ['media', '/ˈmiːdiə/', 'n. 媒体；传媒（复数 media）'],
            ['advertising', '/ˈædvətaɪzɪŋ/', 'n. 广告；广告业'],
            ['society pages', '/səˈsaɪəti peɪdʒ/', 'n. 社交版；社会新闻版'],
            ['celebrities', '/səˈlebrəti/', 'n. 名人'],
            ['comic strips', '/ˈkɒmɪk strɪps/', 'n. 连环漫画'],
            ['glamorous', '/ˈɡlæmərəs/', 'adj. 光鲜亮丽的；迷人的'],
            ['imaginary', '/ɪˈmædʒɪnəri/', 'adj. 想象的；虚构的'],
            ['stereotype', '/ˈsteriətaɪp/', 'n. 刻板印象'],
            ['market', '/ˈmɑːkɪt/', 'n. 市场；客源'],
            ['audience', '/ˈɔːdiəns/', 'n. 读者群；受众'],
            ['user', '/ˈjuːzə(r)/', 'n. 用户'],
            ['example', '/ɪɡˈzɑːmpl/', 'n. 例子']]},
 {'no': 3,
  'unit': 'Unit 4',
  'en': 'Radio',
  'zh': '广播与新媒体的融合',
  'question': 'In the article, the writer illustrates the convergence of the traditional radio with other '
              'new media. Please talk about at least 3 ideas/solutions presented in the article, and how '
              'those ideas/solutions are actualized in most recent years.',
  'key_points': ['Solution 1: embrace convergence - open the station to the Internet and new media.',
                 'Solution 2: focus on uniqueness and thematic content - a strong theme and identity.',
                 "Solution 3: keep radio's own strengths (the live human voice, real-time reporting) and "
                 'combine them with new media.',
                 'Further ideas: the user becomes the producer; interruptive advertising dies; niche '
                 'content; local plus global; recording, archiving and searching.',
                 'Conclusion of the article: media becomes a participatory medium and the listener becomes '
                 'an active contributor.'],
  'lines': [('A',
             "Let's begin with the Unit 4 question: how should traditional radio meet new media, and how are "
             "the article's ideas working today?"),
            ('B',
             'Sure. According to the ⟦article⟧, the answer has three parts. Let me take them one by one.'),
            ('A', 'Please go on.'),
            ('B',
             'The first point is to ⟦embrace⟧ convergence - use the Internet instead of fighting it. The '
             'second point is to focus on ⟦uniqueness⟧ and ⟦thematic⟧ content, because a station needs a '
             "clear theme and its own identity. The third point is to keep radio's own strength, the ⟦live⟧ "
             'human voice and real-time reporting, and combine it with new media technology.'),
            ('B',
             'The article adds more ideas: the ⟦user⟧ should become the producer of his own show; '
             '⟦interruptive⟧ advertising should die, because a few friendly ⟦sponsor⟧s that fit the theme '
             'are better; radio should be local and global at the same time; and everything should be '
             'recorded and ⟦searchable⟧.'),
            ('B',
             'And the live voice is still the real treasure of radio: no recording, no streaming, no delay, '
             'a real broadcast from almost any place. The ⟦audience⟧ of a radio show is a group of people '
             'listening together, not a file.'),
            ('B',
             'Let me quote the textbook: “Unless traditional broadcasters learn how to open themselves to '
             'the inevitable convergence with new media and the Internet they are indeed doomed to a slow '
             'and painful death.”'),
            ('A', 'Could you give an ⟦example⟧?'),
            ('B', 'Let me give you one concrete example.'),
            ('B',
             'Look at podcast apps such as 小宇宙, 喜马拉雅, 网易云音乐 and 荔枝 FM. Many shows are clearly local - a talk '
             'show about one city or one street - and ordinary people make their own audio programmes, so '
             'many famous ⟦anchor⟧s began that way.'),
            ('A', 'And what do you think?'),
            ('B', 'In my opinion, media always follow what people really need.'),
            ('B',
             'And that is why that is why people listen to a live voice in the car instead of a saved '
             'playlist.'),
            ('A', 'One more thing - any tip for us students?'),
            ('B',
             'Yes. Keep the three points in your head and use one clear example. That is enough for three '
             'minutes.'),
            ('A', 'So, in short, what is the answer?'),
            ('B',
             'So the short answer is: converge, focus on a clear theme, keep the live voice, and let the '
             'user produce the content.'),
            ('A',
             'And notice the link with the newspaper: a radio station, like a paper, has to hold its group '
             'of listeners with daily features.'),
            ('B',
             "Exactly. And that is the thread running through the whole book: media follows people's real "
             'needs, and the honest ones last longer.'),
            ('A', "Thank you. That's very clear.")],
  'words': [['article', '/ˈɑːtɪkl/', 'n. （课文）文章'],
            ['media', '/ˈmiːdiə/', 'n. 媒体；传媒（复数 media）'],
            ['embrace', '/ɪmˈbreɪs/', 'v. 欣然接受；拥抱'],
            ['uniqueness', '/juːniːˈknes/', 'n. 独特性'],
            ['thematic', '/θiˈmætɪk/', 'adj. 主题的；专题的'],
            ['live', '/laɪv/', 'adj. 现场的；实时的'],
            ['user', '/ˈjuːzə(r)/', 'n. 用户'],
            ['interruptive', '/ˌɪntəˈrʌptɪv/', 'adj. 打断人的；强行插入的'],
            ['sponsor', '/ˈspɒnsə(r)/', 'n. 赞助商；广告主'],
            ['searchable', '/ˈsɜːtʃəbl/', 'adj. 可检索的'],
            ['anchor', '/ˈæŋkə(r)/', 'n. 主持人；播音员'],
            ['niche', '/niːʃ/', 'n. 细分领域；小众市场'],
            ['audience', '/ˈɔːdiəns/', 'n. 听众群；受众'],
            ['example', '/ɪɡˈzɑːmpl/', 'n. 例子']]},
 {'no': 4,
  'unit': 'Unit 5',
  'en': 'Television',
  'zh': '电视行业造假该怪谁',
  'question': 'According to the article, who should be blamed for the fakery in TV industry? And how can '
              'professionals maintain ethical behavior in challenging situations?',
  'key_points': ['The article blames the industry culture, not only the young and untrained staff.',
                 'Reason 1: the casualization of the industry - deregulation, short-term contracts, no '
                 'formal training system, more people than jobs.',
                 'Reason 2: the buyers demand cheap, reliable formats with cast, suspense and a narrative '
                 'arc, so producers create a dramatic truth and blur reality.',
                 'Reason 3: ratings pressure - new formats are hunted constantly; new people are cast aside '
                 'if they do not deliver quickly.',
                 'Ethics: proper training; honest facts and clear editing rules; editors and producers with '
                 'the power and duty to refuse; real codes, regulators and safe reporting channels.',
                 'For viewers: media literacy - know who makes and who pays for a programme before you judge '
                 'it.'],
  'lines': [('A',
             "Let's begin with the Unit 5 question: who should be blamed for the ⟦fakery⟧ in the TV "
             'industry, and how can professionals keep their ethics?'),
            ('B',
             'Sure. According to the ⟦article⟧, the answer has three parts. Let me take them one by one.'),
            ('A', 'Please go on.'),
            ('B',
             'The first part is the blame. Do not blame only the young and untrained staff; the real blame '
             'lies in the culture of the industry.'),
            ('B',
             'The second part is the reasons. First, the “⟦casualization⟧” of the industry: after '
             '⟦deregulation⟧ and the coming of independent production companies, there is no formal training '
             'system, only short-term ⟦contract⟧s and far more people than jobs. Second, the buyers want '
             'cheap and popular programmes with a cast, with ⟦jeopardy⟧ and a clear ⟦narrative arc⟧, so '
             'producers create a “dramatic truth” and blur reality. Third, ratings pressure: everyone is '
             'hungry for new formats, and a new person whose idea fails quickly is ⟦cast aside⟧.'),
            ('B',
             'The third part is what to do. Proper training for serious factual programmes; honest facts and '
             'clear editing rules, so any ⟦reconstruction⟧ is marked as a reconstruction; clear '
             'responsibility, because the editor and producer must be able to say no and take the blame; and '
             'rules that really work - an industry ⟦code⟧, an independent regulator and a safe way to report '
             'a problem. The ⟦audience⟧ needs honesty as much as the studio does.'),
            ('B',
             'Let me quote the textbook: “Honesty and integrity are nothing to do with age. The problem is '
             'the corroding culture from the buyers.”'),
            ('A', 'Could you give an ⟦example⟧?'),
            ('B', 'Let me give you one concrete example.'),
            ('B',
             'A ⟦docu-soap⟧ puts a camera in a family and then adds a conflict and a neat ending; a “true '
             'story” series hires actors; some talk shows even stage a phone call. And the ⟦audience⟧ is '
             'asked to believe something arranged in advance.'),
            ('A', 'And what do you think?'),
            ('B', 'In my opinion, media always follow what people really need.'),
            ('B',
             'And that is why that is why viewers still trust the programmes that do not need a fake '
             'cliff-hanger.'),
            ('A', 'One more thing - any tip for us students?'),
            ('B',
             'Yes. Keep the three points in your head and use one clear example. That is enough for three '
             'minutes.'),
            ('A', 'So, in short, what is the answer?'),
            ('B',
             'So the short answer is: blame the industry culture, train people, keep the rules real, and ask '
             'three questions as a viewer.'),
            ('A',
             'And notice the link with the film unit: television and film share the same audience, but the '
             'script and the rules are two different stories.'),
            ('B',
             "Exactly. And that is the thread running through the whole book: media follows people's real "
             'needs, and the honest ones last longer.'),
            ('A', "Thank you. That's very clear.")],
  'words': [['article', '/ˈɑːtɪkl/', 'n. （课文）文章'],
            ['media', '/ˈmiːdiə/', 'n. 媒体；传媒（复数 media）'],
            ['fakery', '/ˈfeɪkəri/', 'n. 造假；弄虚作假'],
            ['audience', '/ˈɔːdiəns/', 'n. 观众；受众'],
            ['casualization', '/ˌkæʒuəlaɪˈzeɪʃn/', 'n. 临时化；随意化'],
            ['deregulation', '/dɪˌreɡjʊˈleɪʃn/', 'n. 放松管制'],
            ['contract', '/ˈkɒntrækt/', 'n. 合同；合约'],
            ['jeopardy', '/ˈdʒepədi/', 'n. 悬念'],
            ['narrative arc', '/ˈnærətɪv ɑːk/', 'n. 故事线；叙事弧线'],
            ['cast aside', '/kɑːst əˈsaɪd/', 'v. 抛弃；冷处理'],
            ['reconstruction', '/ˌriːkənˈstrʌkʃn/', 'n. 重演；场景重建'],
            ['docu-soap', '/ˈdɒkjuː səʊp/', 'n. 纪实肥皂剧'],
            ['code', '/kəʊd/', 'n. 行业规范；守则'],
            ['regulator', '/ˈreɡjuleɪtə(r)/', 'n. 监管机构'],
            ['user', '/ˈjuːzə(r)/', 'n. 用户'],
            ['example', '/ɪɡˈzɑːmpl/', 'n. 例子']]},
 {'no': 5,
  'unit': 'Unit 6',
  'en': 'Film',
  'zh': '什么造就一位成功的编剧',
  'question': 'According to the article, what makes a successful playwright? Illustrate your ideas with some '
              'examples.',
  'key_points': ['Structure is important, but what separates a great screenplay from a good one is the '
                 'script itself: the writer makes us care about the people and keeps us reading.',
                 'Four elements: great dialogue, interesting subject matter, sympathetic characters, and '
                 'passion for the story; the rule is write what you know.',
                 'Myth 1: you must write for the current trend - no, the industry moves at lightning speed '
                 'and the trend may be over before the film is released.',
                 'Myth 2: you must be famous - no, unknown writers with a fresh voice are hired; what counts '
                 'is the quality of the work.',
                 'Practical side: agents come in many ways - who you know, right place at right time, '
                 'self-promotion, luck; concentrate on writing something wonderful.'],
  'lines': [('A',
             "Let's begin with the Unit 6 question: according to the article, what makes a successful "
             'playwright?'),
            ('B',
             'Sure. According to the ⟦article⟧, the answer has three parts. Let me take them one by one.'),
            ('A', 'Please go on.'),
            ('B',
             'The first point is that structure matters, but what separates a great screenplay from a good '
             'one is the ⟦script⟧ itself: the writer makes the ⟦audience⟧ care about the people and keeps '
             'them reading. A great script has great ⟦dialogue⟧, interesting subject matter, ⟦sympathetic⟧ '
             'characters and real ⟦passion⟧ for the story, and her rule is simple - write what you know.'),
            ('B',
             'The second point is the two myths. One, you must write for the current ⟦trend⟧ to get '
             'attention - no, the industry moves at lightning speed, and the trend may be over before the '
             'film reaches the street. Two, you must be famous - no, the young ⟦playwright⟧ she hired had '
             'never written a screenplay, and his fresh voice inspired her to take a chance. It is really '
             'about the quality of the work.'),
            ('B',
             'The third point is the practical side. An ⟦agent⟧ comes in many ways - who you know, being in '
             'the right place at the right time, self-promotion or luck - and her advice is to stop worrying '
             'about the agent and write something wonderful, because good work will rise to the top. The '
             '⟦user⟧ of a script is the reader who never sleeps.'),
            ('B',
             'Let me quote the textbook: “Concentrating on writing quality scripts will give you the best '
             'chance for longevity as a writer.”'),
            ('A', 'Could you give an ⟦example⟧?'),
            ('B', 'Let me give you one concrete example.'),
            ('B',
             'Take Coco, 《寻梦环游记》: the family story and Mexican culture are what the writers really knew. '
             'Take 《我不是药神》: the story came from the real patients the director had met.'),
            ('A', 'And what do you think?'),
            ('B', 'In my opinion, media always follow what people really need.'),
            ('B',
             'And that is why that is why a true story still beats a perfect special effect at the box '
             'office.'),
            ('A', 'One more thing - any tip for us students?'),
            ('B',
             'Yes. Keep the three points in your head and use one clear example. That is enough for three '
             'minutes.'),
            ('A', 'So, in short, what is the answer?'),
            ('B',
             'So the short answer is: write what you know, write a lot, and let the quality of the work rise '
             'to the top.'),
            ('A',
             'And notice the link with television: TV and film share the same audience, but the script comes '
             'first and the studio rules come second.'),
            ('B',
             "Exactly. And that is the thread running through the whole book: media follows people's real "
             'needs, and the honest ones last longer.'),
            ('A', "Thank you. That's very clear.")],
  'words': [['article', '/ˈɑːtɪkl/', 'n. （课文）文章'],
            ['media', '/ˈmiːdiə/', 'n. 媒体；传媒（复数 media）'],
            ['script', '/skrɪpt/', 'n. 剧本；脚本'],
            ['dialogue', '/ˈdaɪəlɒɡ/', 'n. 对话；对白'],
            ['sympathetic', '/ˌsɪmpəˈθetɪk/', 'adj. 惹人同情的'],
            ['passion', '/ˈpæʃn/', 'n. 热情；激情'],
            ['trend', '/trend/', 'n. 潮流；趋势'],
            ['playwright', '/ˈpleɪraɪt/', 'n. 剧作家；编剧'],
            ['agent', '/ˈeɪdʒənt/', 'n. 经纪人；代理人'],
            ['query letter', '/ˈkwiəri ˌletə(r)/', 'n. 查询信；自荐信'],
            ['audience', '/ˈɔːdiəns/', 'n. 观众；读者'],
            ['user', '/ˈjuːzə(r)/', 'n. 用户'],
            ['example', '/ɪɡˈzɑːmpl/', 'n. 例子']]},
 {'no': 6,
  'unit': 'SF and Technologies',
  'en': 'Science Fiction and Technology',
  'zh': '科技公司如何从科幻获得灵感',
  'question': 'According to the article, how do the tech companies seek inspirations from science fiction '
              'while developing new technologies?',
  'key_points': ['Science fiction works as a future report: the writer imagines the technology first, and '
                 'engineers build it later.',
                 'Example 1: the video phone - 2001: A Space Odyssey and the early video phones of AT&T.',
                 'Example 2: touch screens and handwriting input - sci-fi stories, the 1980s digital '
                 'notepad, the phone touch screen.',
                 'Example 3: voice assistants - HAL 9000 and Star Trek are close relatives of Siri, 小爱同学 and '
                 'Amazon Echo.',
                 'Example 4: virtual reality - Snow Crash and Hyperion describe a world entered with a '
                 'device you wear.',
                 'The warning side: 1984 warns about surveillance, Brave New World about drugs and '
                 'engineered happiness.'],
  'lines': [('A',
             "Let's begin with the SF question: how do tech companies get their ⟦inspiration⟧ from science "
             'fiction?'),
            ('B',
             'Sure. According to the ⟦article⟧, the answer has three parts. Let me take them one by one.'),
            ('A', 'Please go on.'),
            ('B',
             'The first point is the definition: science fiction works like a future report. The writer '
             'imagines a technology first, and engineers build it later.'),
            ('B',
             'The second point is the examples. The video phone appears in 2001: A Space Odyssey, and AT&T '
             'really built one in the 1960s. Old stories show people writing with a finger on a flat screen, '
             'which became the first digital notepad and later the phone touch screen. HAL 9000 and the '
             'computer voice of Star Trek are close relatives of Siri, 小爱同学 and Amazon Echo. And Snow Crash '
             'describes a world the ⟦audience⟧ enters with a ⟦device⟧ you wear.'),
            ('B',
             'The third point is the warning side. 1984 warns us about ⟦surveillance⟧, Brave New World warns '
             'about drugs and the loss of ⟦privacy⟧, and many stories ask what happens if a machine does not '
             'follow human rules. That is why companies ask writers for help. Every ⟦user⟧ of a new '
             'technology should ask the same questions the writers ask.'),
            ('B',
             'Let me quote the textbook: “Science fiction is often a future report: a writer imagines a '
             'technology first, and years later engineers build something similar.”'),
            ('A', 'Could you give an ⟦example⟧?'),
            ('B', 'Let me give you one concrete example.'),
            ('B',
             'Space travel was imagined in Jules Verne and H. G. Wells long before it was real, and some '
             'companies now hire science-fiction writers as advisers.'),
            ('A', 'And what do you think?'),
            ('B', 'In my opinion, media always follow what people really need.'),
            ('B',
             'And that is why that is why a good science-fiction story is often the first sketch of a '
             'product.'),
            ('A', 'One more thing - any tip for us students?'),
            ('B',
             'Yes. Keep the three points in your head and use one clear example. That is enough for three '
             'minutes.'),
            ('A', 'So, in short, what is the answer?'),
            ('B',
             'So the short answer is: read the future report early, take the good ideas, and keep the '
             'warnings.'),
            ('A',
             'And notice the link with the first topic: the phone in your hand is a medium, and science '
             'fiction is one of the places where new media get their shape.'),
            ('B',
             "Exactly. And that is the thread running through the whole book: media follows people's real "
             'needs, and the honest ones last longer.'),
            ('A', "Thank you. That's very clear.")],
  'words': [['article', '/ˈɑːtɪkl/', 'n. （课文）文章'],
            ['media', '/ˈmiːdiə/', 'n. 媒体；传媒（复数 media）'],
            ['inspiration', '/ˌɪnspəˈreɪʃn/', 'n. 灵感；启发'],
            ['device', '/dɪˈvaɪs/', 'n. 设备；装置'],
            ['surveillance', '/sɜːˈveɪləns/', 'n. 监视；监控'],
            ['privacy', '/ˈprɪvəsi/', 'n. 隐私'],
            ['engineer', '/ˌendʒɪˈnɪə(r)/', 'n. 工程师'],
            ['rocket', '/ˈrɒkɪt/', 'n. 火箭'],
            ['scale', '/skeɪl/', 'n. 规模；体量'],
            ['audience', '/ˈɔːdiəns/', 'n. 观众；用户'],
            ['user', '/ˈjuːzə(r)/', 'n. 用户'],
            ['example', '/ɪɡˈzɑːmpl/', 'n. 例子']]}]
