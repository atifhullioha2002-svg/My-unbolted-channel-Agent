"""Move label dots on frames already rendered: text -> frame range, dot shift, label offset. Runs once per frame (marks 'fx')."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))+'/out/raw/'
FIX = [('Bone', 2400, 2700, -300, -100, -330, -150), ('Shoes', 2700, 3000, 0, 150, 280, 130)]
for s, a, b, x, y, dx, dy in FIX:
    n = 0
    for f in range(a, b):
        p = f'{D}f{f:05d}.json'
        if not os.path.exists(p): continue
        o = json.load(open(p)); ch = False
        for l in o:
            if l.get('s') == s and not l.get('fx'): l['x'] += x; l['y'] += y; l['dx'] = dx; l['dy'] = dy; l['fx'] = 1; ch = True; n += 1
        if ch: json.dump(o, open(p, 'w'))
    print(s, n)
# "Skin" flashed for under half a second
for f in range(2160, 2190):
    p = f'{D}f{f:05d}.json'
    if os.path.exists(p): o = json.load(open(p)); json.dump([l for l in o if l.get('s') != 'Skin'], open(p, 'w'))
