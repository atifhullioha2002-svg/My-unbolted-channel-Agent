"""python3.11 fill.py RAWDIR A B : make the missing in-between frames with RIFE (only where both neighbours exist)"""
import sys, os, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rife'))
from rife import interp
d, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); P = lambda f: f'{d}/f{f:05d}.jpg'; n = 0
for f in range(a, b):
    if os.path.exists(P(f)) or f % 2 == 0: continue
    if os.path.exists(P(f-1)) and os.path.exists(P(f+1)): cv2.imwrite(P(f)[:-4]+'.tmp.jpg', interp(cv2.imread(P(f-1)), cv2.imread(P(f+1))), [1, 96]); os.rename(P(f)[:-4]+'.tmp.jpg', P(f)); n += 1
print('filled', n)
