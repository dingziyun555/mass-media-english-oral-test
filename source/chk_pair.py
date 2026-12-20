import sys
sys.path.insert(0, 'work')
import data_pair as P
import build_common as B
tot = sum(len(t.split()) for _, t in P.LINES)
a = sum(len(t.split()) for s, t in P.LINES if s == 'A')
b = sum(len(t.split()) for s, t in P.LINES if s == 'B')
print('lines', len(P.LINES), 'total', tot, 'A', a, 'B', b)
print('A min', round(a/130,1), 'B min', round(b/130,1), 'total min', round(tot/130,1))
wm = {w[0].lower(): w for w in P.WORDS}
bad = []
for s, t in P.LINES:
    for k, v in B.split_marks(t):
        if k == 'm' and B.lookup(v, wm) is None:
            bad.append(v)
print('unmatched', bad)