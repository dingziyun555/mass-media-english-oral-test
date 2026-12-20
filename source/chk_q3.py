import sys
sys.path.insert(0, 'work')
import data_q3 as S, data_q as Q, build_common as B
for v in ('A', 'B'):
    ps = S.SCRIPTS[v]
    w = sum(len(p.split()) for p in ps)
    wm = {x[0].lower(): x for x in Q.VOCAB[3]}
    bad = [val for p in ps for k, val in B.split_marks(p) if k == 'm' and B.lookup(val, wm) is None]
    print(v, len(ps), 'paras', w, 'words', round(w / 130.0, 1), 'min', 'unmatched:', bad)