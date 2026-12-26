"""python3.11 hard.py RAWDIR A B : print the in-between frames that fill.py could not make cleanly (tips of growing waves, fast small things).
Check: from two neighbouring in-between frames the real frame between them is made again; where that differs, they are not good enough. They are then rendered for real."""
import sys, os, cv2, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rife'))
from rife import interp
d, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); C = {}; out = set()
def fr(f):
    if f not in C:
        for k in [k for k in C if k < f-3]: del C[k]
        C[f] = cv2.resize(cv2.imread(f'{d}/f{f:05d}.jpg'), (960, 540), interpolation=3)
    return C[f]
real = lambda f: os.path.exists(f'{d}/f{f:05d}.real')
for f in range(a+(a % 2), b, 2):
    if f-1 < a or f+1 >= b or (real(f-1) and real(f+1)): continue
    A, B, M = fr(f-1), fr(f+1), fr(f)
    if max(np.abs(A.astype('f4')-M).mean(), np.abs(B.astype('f4')-M).mean()) > 12: continue        # a cut: both sides are rendered already
    m = cv2.blur(np.abs(interp(A, B).astype('f4')-M).max(2), (9, 9))
    if m.max() > 45 and (m > 40).sum() > 20: out |= {f-1, f+1}
print(*[f for f in sorted(out) if not real(f)])
