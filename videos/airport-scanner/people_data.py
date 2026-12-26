"""Turns the CC0 MakeHuman base mesh and shape targets into people.npz. python3 people_data.py MPFB_DATA_DIR"""
import sys, json, gzip, numpy as np
D = sys.argv[1]; V = []; UV = []; G = {}; g = None
for l in open(D+'/3dobjs/base.obj'):
    p = l.split()
    if not p: continue
    if p[0] == 'v': V.append([float(x) for x in p[1:4]])
    elif p[0] == 'vt': UV.append([float(x) for x in p[1:3]])
    elif p[0] in 'go': g = p[1]
    elif p[0] == 'f': G.setdefault(g, []).append([[int(y) for y in x.split('/')[:2]] for x in p[1:]])
V = np.array(V); out = {}
def T(n):
    d = np.zeros_like(V)
    for l in gzip.open(f'{D}/targets/macrodetails/{n}.target.gz', 'rt'):
        p = l.split()
        if len(p) == 4 and p[0][0] != '#': d[int(p[0])] = [float(x) for x in p[1:]]
    return d
for s in ('male', 'female'):
    u = T(f'universal-{s}-young-averagemuscle-averageweight'); old = T(f'universal-{s}-old-averagemuscle-averageweight')
    for e in ('caucasian', 'african', 'asian'):
        out[f'V_{s}_{e}'] = V+u+T(f'{e}-{s}-young'); out[f'V_{s}_{e}_mid'] = V+.55*(u+T(f'{e}-{s}-young'))+.45*(old+T(f'{e}-{s}-old'))
for k in list(out): out[k] = (out[k][:, [2, 0, 1]]*.1).astype('f4')
for n in ('body', 'helper-tights', 'helper-hair', 'helper-l-eye', 'helper-r-eye'):
    F = G[n]; out['F_'+n] = np.array([[c[0]-1 for c in (f if len(f) == 4 else f+[f[-1]])] for f in F], 'i4'); out['U_'+n] = np.array([[UV[c[1]-1] for c in (f if len(f) == 4 else f+[f[-1]])] for f in F], 'f4')
J = {k: sorted({c[0]-1 for f in G[k] for c in f}) for k in G if k.startswith('joint-')}
W = json.load(open(D+'/rigs/standard/weights.game_engine.json'))['weights']; N = ['pelvis', 'spine', 'neck', 'head', 'ua_l', 'la_l', 'hand_l', 'ua_r', 'la_r', 'hand_r', 'th_l', 'ca_l', 'ft_l', 'th_r', 'ca_r', 'ft_r']
def to(k):
    s = k[-2:]
    if k in ('pelvis', 'Root'): return 'pelvis'
    if k[:5] == 'spine' or k[:4] == 'clav': return 'spine'
    if k == 'neck_01': return 'neck'
    if k == 'head': return 'head'
    return {'upperarm': 'ua', 'lowerarm': 'la', 'thigh': 'th', 'calf': 'ca', 'foot': 'ft', 'ball': 'ft'}.get(k[:-2], 'hand')+s
w = np.zeros((len(V), len(N)), 'f4')
for k, l in W.items():
    for i, x in l: w[i, N.index(to(k))] += x
w /= np.maximum(w.sum(1, keepdims=True), 1e-6); out['W'] = w
for n, j in dict(hip='joint-pelvis', neck='joint-neck', head='joint-head', sh_l='joint-l-shoulder', el_l='joint-l-elbow', wr_l='joint-l-hand', sh_r='joint-r-shoulder', el_r='joint-r-elbow', wr_r='joint-r-hand', th_l='joint-l-upper-leg', kn_l='joint-l-knee', an_l='joint-l-ankle', th_r='joint-r-upper-leg', kn_r='joint-r-knee', an_r='joint-r-ankle').items(): out['J_'+n] = np.array(J[j], 'i4')
np.savez_compressed('people.npz', **out)
for k in ('V_male_caucasian', 'V_female_african'):
    v = out[k]; b = np.unique(out['F_body']); print(k, v[b].min(0), v[b].max(0), 'eye', v[np.unique(out['F_helper-l-eye'])].mean(0))
print((w.sum(1) < .5).sum(), len(out['F_body']), len(out['F_helper-tights']), len(out['F_helper-hair']))
