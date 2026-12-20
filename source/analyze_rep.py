# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, "work")
from collections import Counter
import build_common as B
import data_int as I
import data_dlg_a as A
import data_dlg_b as Bb

STOP = set("""a an the is are was were be been being to of and in on at for from with as by that this these those it its
you your we our they their he him his she her them i me my not no but if so than then there here what which who when
where how why all any both each more most other some such only own same too very just also can could would will shall
may might must do does did doing have has had having about into over under again further once because while during
before after above below up down out off between through against within without across behind beyond upon toward
toward towards near per via yet still ever never always every least less much many few own""".split())

def content_words(text):
    ws = [w.lower().strip(".,;:!?\"'()[]") for w in B.plain(text).split()]
    return set(w for w in ws if w and w not in STOP and len(w) > 2)

def metrics(dialogues, label):
    total_lines = 0
    total_words = 0
    shared_line_words = 0
    shared_line_count = 0
    line_index = {}
    all_words = Counter()
    per = []
    for d in dialogues:
        lines = d["lines"]
        total_lines += len(lines)
        for spk, t in lines:
            w = len(t.split())
            total_words += w
        per.append(content_words(" ".join(t for _, t in lines)))
    # sentence identity across dialogues
    counter = Counter()
    for d in dialogues:
        for spk, t in d["lines"]:
            counter[B.plain(t)] += 1
    for d in dialogues:
        for spk, t in d["lines"]:
            plain = B.plain(t)
            if counter[plain] >= 2:
                shared_line_count += 1
                shared_line_words += len(t.split())
    for s in per:
        for w in s:
            all_words[w] += 1
    distinct = len(all_words)
    repeated = sum(1 for w, c in all_words.items() if c >= 2)
    # pairwise jaccard
    pairs = []
    for i in range(len(per)):
        for j in range(i + 1, len(per)):
            inter = len(per[i] & per[j])
            union = len(per[i] | per[j])
            pairs.append(inter / union if union else 0)
    print("=== %s ===" % label)
    print("  篇数 %d | 句数 %d | 词数 %d" % (len(dialogues), total_lines, total_words))
    print("  完全相同句: %d 句 (占 %.0f%%)，占词数 %.0f%%" % (
        shared_line_count, 100.0 * shared_line_count / total_lines, 100.0 * shared_line_words / total_words))
    print("  词汇复现率: %d/%d = %.0f%%（在两篇以上出现的内容词）" % (repeated, distinct, 100.0 * repeated / distinct))
    print("  两两内容词重合率(Jaccard)平均 %.0f%%" % (100.0 * sum(pairs) / len(pairs)))
    return dict(lines=total_lines, words=total_words, shared_lines=shared_line_count,
                shared_line_ratio=100.0 * shared_line_count / total_lines,
                shared_word_ratio=100.0 * shared_line_words / total_words,
                vocab_repeat=100.0 * repeated / distinct, jaccard=100.0 * sum(pairs) / len(pairs))

old = metrics(A.DIALOGUES + Bb.DIALOGUES, "旧版：六篇分开稿（Pair Dialogue Scripts）")
new = metrics(I.DIALOGUES, "新版：整合稿 v2（六篇共用骨架）")
print()
print("对比：句级重复 %.0f%% -> %.0f%% ；共享句词占比 %.0f%% -> %.0f%% ；词汇复现率 %.0f%% -> %.0f%% ；两两重合 %.0f%% -> %.0f%%" % (
    old["shared_line_ratio"], new["shared_line_ratio"], old["shared_word_ratio"], new["shared_word_ratio"],
    old["vocab_repeat"], new["vocab_repeat"], old["jaccard"], new["jaccard"]))
