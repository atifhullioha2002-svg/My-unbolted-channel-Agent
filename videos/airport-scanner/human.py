"""Realistic people: MakeHuman CC0 body, clothes grown from the body, same Person API as kit.py (pose/at/root/el...)."""
import numpy as np
from real import *
from real import _mats, _tex, _n1, _tone
from mathutils import noise as MN
P_ = np.load(HERE+'/people.npz'); W_ = P_['W']; JN = ['pelvis', 'spine', 'neck', 'head', 'ua_l', 'la_l', 'hand_l', 'ua_r', 'la_r', 'hand_r', 'th_l', 'ca_l', 'ft_l', 'th_r', 'ca_r', 'ft_r']; JI = {n: i for i, n in enumerate(JN)}
HAIR = ['1f1510', '0d0a09', '4a2f1a', '1a1310', '6b4a2a', '100c0b']
SKT = [(.56, .33, .22), (.17, .075, .038), (.64, .41, .29), (.36, .19, .105), (.47, .265, .165), (.10, .045, .024)]
def _skin(k):
    q = ('skin', k)
    if q in _mats: return _mats[q]
    m = bpy.data.materials.new(str(q)); m.use_nodes = True; t = m.node_tree; p = t.nodes['Principled BSDF']; L = t.links.new; c = SKT[k]; n, _, _ = _tex(m, 'fine', .46, .22, 900)
    mx = _n1(t, 'Mix', data_type='RGBA'); mx.inputs['A'].default_value = (*[x*.86 for x in c], 1); mx.inputs['B'].default_value = (min(1, c[0]*1.12), c[1]*1.0, c[2]*.98, 1); L(n.outputs[0], mx.inputs['Factor'])
    im = _n1(t, 'TexImage'); im.image = bpy.data.images.load(HERE+'/lips_mask.jpg', check_existing=True); im.image.colorspace_settings.name = 'Non-Color'; lp = _n1(t, 'Mix', data_type='RGBA'); L(im.outputs[0], lp.inputs['Factor']); L(mx.outputs['Result'], lp.inputs['A']); lp.inputs['B'].default_value = (c[0]*.78, c[1]*.5, c[2]*.5, 1)
    br = _n1(t, 'VertexColor', layer_name='hair'); hb = _n1(t, 'Mix', data_type='RGBA'); L(br.outputs[0], hb.inputs['Factor']); L(lp.outputs['Result'], hb.inputs['A']); hb.inputs['B'].default_value = (.022, .014, .01, 1); L(hb.outputs['Result'], p.inputs['Base Color'])
    p.inputs['Subsurface Weight'].default_value = .2; p.inputs['Subsurface Radius'].default_value = (.01, .004, .002); p.inputs['Subsurface Scale'].default_value = 1; p.inputs['Specular IOR Level'].default_value = .4; _mats[q] = m; return m
def _hairm(k):
    q = ('hairm', k)
    if q in _mats: return _mats[q]
    m = bpy.data.materials.new(str(q)); m.use_nodes = True; t = m.node_tree; p = t.nodes['Principled BSDF']; L = t.links.new; c = srgb(HAIR[k]); tc = _n1(t, 'TexCoord'); mp = _n1(t, 'Mapping'); mp.inputs['Scale'].default_value = (260, 420, 26); L(tc.outputs['Object'], mp.inputs[0]); n = _n1(t, 'TexNoise'); n.inputs['Scale'].default_value = 1; n.inputs['Detail'].default_value = 4; L(mp.outputs[0], n.inputs['Vector'])
    mx = _n1(t, 'Mix', data_type='RGBA'); mx.inputs['A'].default_value = (*[x*.35 for x in c], 1); mx.inputs['B'].default_value = (*[x*1.5+.006 for x in c], 1); L(n.outputs[0], mx.inputs['Factor']); L(mx.outputs['Result'], p.inputs['Base Color']); b = _n1(t, 'Bump'); b.inputs['Strength'].default_value = .9; b.inputs['Distance'].default_value = .004; L(n.outputs[0], b.inputs['Height']); L(b.outputs[0], p.inputs['Normal']); p.inputs['Roughness'].default_value = .48; _mats[q] = m; return m
def FAB(c, sc_=1100, wr=1.):
    """woven cloth with soft folds"""
    q = ('fab', c, wr)
    if q in _mats: return _mats[q]
    m = bpy.data.materials.new(str(q)); m.use_nodes = True; _, p, t = _tex(m, 'fine', .82, .3, sc_); L = t.links.new; s = [x*.8 for x in _tone(c, 0)]; n = _n1(t, 'TexNoise'); n.inputs['Scale'].default_value = 7; n.inputs['Detail'].default_value = 3; n.inputs['Distortion'].default_value = 1.2; tc = _n1(t, 'TexCoord'); mp = _n1(t, 'Mapping'); mp.inputs['Scale'].default_value = (1.6, 1.6, .7); L(tc.outputs['Object'], mp.inputs[0]); L(mp.outputs[0], n.inputs['Vector'])
    b = _n1(t, 'Bump'); b.inputs['Strength'].default_value = .5*wr; b.inputs['Distance'].default_value = .03; L(n.outputs[0], b.inputs['Height']); old = p.inputs['Normal'].links[0].from_node; L(b.outputs[0], old.inputs['Normal']); mx = _n1(t, 'Mix', data_type='RGBA'); mx.inputs['A'].default_value = (*[x*.72 for x in s], 1); mx.inputs['B'].default_value = (*[min(1, x*1.12) for x in s], 1); L(n.outputs[0], mx.inputs['Factor']); L(mx.outputs['Result'], p.inputs['Base Color']); p.inputs['Sheen Weight'].default_value = .2; _mats[q] = m; return m
def _strandm(k):
    q = ('strand', k)
    if q in _mats: return _mats[q]
    m = bpy.data.materials.new(str(q)); m.use_nodes = True; t = m.node_tree; p = t.nodes['Principled BSDF']; c = srgb(HAIR[k]); g = _n1(t, 'NewGeometry'); mx = _n1(t, 'Mix', data_type='RGBA'); mx.inputs['A'].default_value = (*[x*.45 for x in c], 1); mx.inputs['B'].default_value = (*[x*1.25+.004 for x in c], 1); t.links.new(g.outputs['Random Per Island'], mx.inputs['Factor']); t.links.new(mx.outputs['Result'], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .58; p.inputs['Specular IOR Level'].default_value = .35; _mats[q] = m; return m
EYEM = {}
def _eye(c):
    if c in EYEM: return EYEM[c]
    m = bpy.data.materials.new('eye'); m.use_nodes = True; t = m.node_tree; p = t.nodes['Principled BSDF']; a = _n1(t, 'VertexColor', layer_name='iris'); r = _n1(t, 'ValToRGB'); e = r.color_ramp; e.elements.new(.5); e.elements.new(.6); e.elements.new(.7)
    for q, (x, cc) in zip(e.elements, [(0, (.62, .58, .55)), (.60, (.6, .56, .53)), (.68, tuple(y*.5 for y in srgb(c))), (.8, srgb(c)), (.9, (.004, .004, .004))]): q.position = x; q.color = (*cc, 1)
    t.links.new(a.outputs[0], r.inputs[0]); t.links.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .06; EYEM[c] = m; return m
def _nbr(F, n):
    E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]], F[:, [3, 0]]]); E = E[E[:, 0] != E[:, 1]]; E = np.unique(np.sort(E, 1), axis=0); return E
def _smooth(v, E, k, w=None):
    d = np.bincount(E.ravel(), minlength=len(v)).astype('f4')
    for _ in range(k):
        s = np.stack([np.bincount(E[:, 0], v[E[:, 1], a], len(v))+np.bincount(E[:, 1], v[E[:, 0], a], len(v)) for a in range(3)], 1)/np.maximum(d, 1)[:, None]; q = np.where(d[:, None] > 0, s, v); v = v+(q-v)*(.6 if w is None else .6*w[:, None])
    return v
def _normals(v, F):
    n = np.cross(v[F[:, 2]]-v[F[:, 0]], v[F[:, 3]]-v[F[:, 1]]); r = np.zeros_like(v)
    for a in range(4): np.add.at(r, F[:, a], n)
    return r/np.maximum(np.linalg.norm(r, axis=1, keepdims=True), 1e-9)
def _nz(v, f, s=0): return np.array([MN.noise(Vector((p[0]*f, p[1]*f, p[2]*f+s))) for p in v], 'f4')
HAIRS = []           # (fine hair, light hair for people far from the camera, person)
class Part:
    """one skinned mesh: rest verts, weights, faces"""
    def __init__(s, v, w, F, mt, parent, uv=None, attrs=(), mi=None, sub=0):
        u, inv = np.unique(F, return_inverse=True); F = inv.reshape(F.shape); s.v = v[u].astype('f4'); s.w = w[u]; me = s.me = bpy.data.meshes.new('hp'); fs = [tuple(dict.fromkeys(f.tolist())) for f in F]; keep = [i for i, f in enumerate(fs) if len(f) > 2]; me.from_pydata(s.v.tolist(), [], [fs[i] for i in keep])
        for m in (mt if isinstance(mt, list) else [mt]): me.materials.append(m)
        me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
        if mi is not None: me.polygons.foreach_set('material_index', mi[keep])
        if uv is not None:
            l = me.uv_layers.new(name='uv'); l.data.foreach_set('uv', np.concatenate([uv[i][:len(fs[i])] for i in keep]).ravel())
        for n, a in attrs: c = me.color_attributes.new(n, 'FLOAT_COLOR', 'POINT'); a = a[u]; c.data.foreach_set('color', np.stack([a, a, a, np.ones_like(a)], 1).astype('f4').ravel())
        me.validate(); s.o = bpy.data.objects.new('hp', me); link(s.o, parent)
        if sub: q = s.o.modifiers.new('s', 'SUBSURF'); q.levels = 0; q.render_levels = sub
class Person(kit.Person):
    def __init__(s, k=0, p=(0, 0, 0), yaw=0, officer=False, parent=None, dress=None, hat=False, beard=False, h=1.):
        fem = k % 3 == 1; s.root = empty(p, parent); s.root.rotation_euler.z = yaw; s.h = h*(.965 if fem else 1.); s.root.scale = (s.h,)*3; r = s.root
        s.hip = empty((0, 0, .92), r); s.sp = empty((0, 0, 0), s.hip); s.neck = empty((0, 0, .57), s.sp); s.head = empty((0, 0, .1), s.neck); s.sh = []; s.el = []; s.th = []; s.kn = []
        for q in (-1, 1): a = empty((0, q*.195, .49), s.sp); s.sh.append(a); s.el.append(empty((0, 0, -.27), a)); t = empty((0, q*.088, -.04), s.hip); s.th.append(t); s.kn.append(empty((0, 0, -.42), t))
        eth = ['caucasian', 'african', 'caucasian', 'asian', 'caucasian', 'african'][k % 6]; V = P_[f"V_{'female' if fem else 'male'}_{eth}"+('_mid' if k % 6 in (2, 4) else '')].copy(); J = {n[2:]: V[P_[n]].mean(0) for n in P_.files if n[:2] == 'J_'}
        o = J['hip'].copy(); fz = V[np.unique(P_['F_body'])][:, 2].min(); o[2] = fz-.018; V = V-o; s.J = {n: x-o for n, x in J.items()}; J = s.J; s.parts = []; sk = _skin(k % 6); B = P_['F_body']; Wb = W_; dom = Wb.argmax(1); arm = np.isin(dom, [JI[x] for x in ('ua_l', 'la_l', 'ua_r', 'la_r', 'hand_l', 'hand_r')])
        # how far along arm (0 shoulder, 1 elbow, 2 wrist) and leg
        def along(a, b): d = J[b]-J[a]; return ((V-J[a])@d)/(d@d)
        ar = np.zeros(len(V)); 
        for q in 'lr': u = along('sh_'+q, 'el_'+q); f = along('el_'+q, 'wr_'+q); mk = (V[:, 1] > 0) == (q == 'l'); ar = np.where(mk & arm, np.where((f > 0) & (u > .75), 1+f, np.minimum(u, 1.02)), ar)
        waist = J['hip'][2]+.055; ank = J['an_l'][2]+.02; long = officer or k % 2 == 0 and not officer and k % 4 == 2; sl = 1.9 if long else .72; nk = J['neck'][2]+.012
        z = V[:, 2]; inS = (z > waist-.05) & (z < nk+.02) & (ar < sl) & ~np.isin(dom, [JI['head'], JI['hand_l'], JI['hand_r']]); inT = (z < waist+.01) & (z > ank-.03) & ~arm; ft = np.isin(dom, [JI['ft_l'], JI['ft_r']]) & (z < .11)
        # shirt and trousers are grown from the smooth body suit
        E = _nbr(B, len(V)); n = _normals(V, B); hem = waist-.03 if officer else waist-.085; body_ = ~np.isin(dom, [JI['head'], JI['hand_l'], JI['hand_r']]); N0 = J['neck']+np.array([.012, 0, -.012]); nr = np.linalg.norm((V-N0)*np.array([1, 1, 1.15]), axis=1); LA = np.linalg.norm(J['el_l']-J['sh_l'])
        fld = np.where(arm & (ar > .25), (sl-ar)*LA, np.minimum(z-hem, nr-(.082 if officer else .092))); fld = np.minimum(fld, N0[2]+.045-z); fld = np.where(dom == JI['head'], -.1, fld); fld = np.where(np.isin(dom, [JI['hand_l'], JI['hand_r']]), -.05, fld); flt = np.minimum(waist+.012-z, z-(ank-.045)); flt = np.where(arm, -.05, flt)
        fS = (fld[B] > 0).any(1); fT = (flt[B] > 0).any(1) & ~arm[B].any(1)
        def trim(q, f):          # cut edge: points past the line slide back along their edges onto it
            a = np.concatenate([E, E[:, ::-1]]); a = a[(f[a[:, 0]] <= 0) & (f[a[:, 1]] > 0)]; t = (f[a[:, 1]]/(f[a[:, 1]]-f[a[:, 0]]))[:, None]; p = q[a[:, 1]]+(q[a[:, 0]]-q[a[:, 1]])*t; c = np.bincount(a[:, 0], minlength=len(q)); m_ = np.stack([np.bincount(a[:, 0], p[:, x], len(q)) for x in range(3)], 1); q = q.copy(); k_ = c > 0; q[k_] = m_[k_]/c[k_, None]
            out_ = (f <= 0) & ~k_; a = np.concatenate([E, E[:, ::-1]]); a = a[out_[a[:, 0]] & k_[a[:, 1]]]; c = np.bincount(a[:, 0], minlength=len(q)); m_ = np.stack([np.bincount(a[:, 0], q[a[:, 1], x], len(q)) for x in range(3)], 1); k2 = c > 0; q[k2] = m_[k2]/c[k2, None]; return q
        base = _smooth(V, E, 14 if fem else 18, body_.astype('f4'))
        # a shirt hangs from chest and shoulder blades instead of clinging: polar envelope of the torso, draped downwards
        tor = body_ & ~arm & (z > hem-.12); shz = J['sh_l'][2]; NT, NZ = 40, 44; z0, z1 = hem-.12, shz+.04; cx = np.interp(z, [z0, z1], [J['hip'][0], J['neck'][0]-.01]); th = np.arctan2(base[:, 1], base[:, 0]-cx); rr = np.hypot(base[:, 1], base[:, 0]-cx); it = ((th/(2*math.pi)+.5)*NT).astype(int) % NT; iz = np.clip(((z-z0)/(z1-z0)*NZ).astype(int), 0, NZ-1); g = np.zeros((NZ, NT)); np.maximum.at(g, (iz[tor], it[tor]), rr[tor])
        for _ in range(6): g = np.where(g > 0, g, np.maximum.reduce([np.roll(g, 1, 1), np.roll(g, -1, 1), np.vstack([g[1:], g[-1:]]), np.vstack([g[:1], g[:-1]])]))
        for a_ in range(NZ-2, -1, -1): g[a_] = np.maximum(g[a_], g[a_+1]-(.0022 if not fem else .0045))
        for _ in range(5): h_ = np.vstack([g[:1], g, g[-1:]]); g = (g*2+np.roll(g, 1, 1)+np.roll(g, -1, 1)+h_[:-2]+h_[2:])/6
        fz = np.clip((z-z0)/(z1-z0)*NZ-.5, 0, NZ-1.001); ft_ = ((th/(2*math.pi)+.5)*NT-.5) % NT; a0, b0 = fz.astype(int), ft_.astype(int); u_, v_ = fz-a0, ft_-b0; g2 = lambda a, b: g[a, b % NT]; re = (g2(a0, b0)*(1-v_)+g2(a0, b0+1)*v_)*(1-u_)+(g2(a0+1, b0)*(1-v_)+g2(a0+1, b0+1)*v_)*u_; wt_ = tor*np.clip((shz-.05-z)/.09, 0, 1); wt_ = _smooth(np.repeat(wt_[:, None], 3, 1), E, 3)[:, 0]*(~arm); rn = rr+(np.maximum(re, rr)-rr)*wt_; bs = base.copy(); bs[:, 0] = cx+(base[:, 0]-cx)*rn/np.maximum(rr, 1e-4); bs[:, 1] = base[:, 1]*rn/np.maximum(rr, 1e-4)
        nb = _normals(base, B); ns = _normals(bs, B); wz = np.clip((nk-z)/.5, 0, 1); off = .009+.004*wz*(1-np.clip(ar, 0, 1))+.006*(ar > 0); Vs = bs+ns*(off+.010*_nz(base, 9, k)*wz)[:, None]; Vs = np.where((((Vs-V)*n).sum(1) < .006)[:, None] & (wt_ < .5)[:, None], V+n*.007, Vs); Vs = _smooth(Vs, E, 3); Vs = trim(Vs, fld)
        leg = np.clip((J['kn_l'][2]+.12-z)/.35, 0, 1); Vt = base+nb*(.011+.02*leg+.007*_nz(base, 8, k+5)*(1+leg))[:, None]; Vt = _smooth(Vt, E, 2); Vt = trim(Vt, flt)
        top = dress or ('24406b' if officer else ['4a6f94', '8e3f3b', '2f6e66', 'b08a45', '5a4a78', '4c5866', '8f4a68', '476b4a'][k % 8]); bot = '1a2230' if officer else ['2c3a52', '4b443c', '23272f', '4f535c'][k % 4]
        hid = (fld > .02) | (flt > .035) | ((fld > 0) & (flt > 0)) | ft; fB = ~hid[B].all(1)
        ey = [V[np.unique(P_[f'F_helper-{q}-eye'])] for q in 'lr']; ec = [e.mean(0) for e in ey]; er = np.ptp(ey[0][:, 2])/2
        br = np.zeros(len(V))
        for c in ec: dy = (V[:, 1]-c[1])*np.sign(c[1]); dz = V[:, 2]-c[2]-.0215+.22*np.abs(dy-.011); br = np.maximum(br, np.clip(1.2-np.abs(dz)/.0048, 0, 1)*np.clip((.022-np.abs(dy-.006))/.007, 0, 1)*(V[:, 0] > c[0]-.03)*(dom == JI['head']))
        belt = (V[B][:, :, 2].mean(1) > waist-.035)[fT].astype('i4'); s.add(Vs, B[fS], FAB(top)); s.add(Vt, B[fT], [FAB(bot, wr=.8), M('17130f', .4)], mi=belt if officer else None)
        for i, q in enumerate('lr'): F = P_[f'F_helper-{q}-eye']; a = np.zeros(len(V)); u = np.unique(F); d = V[u]-ec[i]; d /= np.linalg.norm(d, axis=1, keepdims=True); a[u] = np.clip(1-np.arccos(np.clip(d[:, 0], -1, 1))/1.5, 0, 1); s.add(V, F, _eye(['3f2a1a', '1f130c', '4a6b80', '2a1a10'][k % 4]), attrs=[('iris', a)])
        # hair: scalp grown outwards, thick on top, thin at the edges
        hc = np.array([ec[0][0]-.085, 0, ec[0][2]+.035]); d = V-hc; hx = d[:, 0]; hh = d[:, 2]; fr = np.where(hx > 0, .03+.35*np.maximum(0, .1-hx)*0+.02*(hx/.08), 0); line = np.where(hx > .02, .004+.3*(hx-.02), np.where(hx > -.03, .004-1.1*(.02-hx), -.08)); m = (dom == JI['head']) & (hh > line) & (np.abs(d[:, 1]) < .2) & (~((hx > .062) & (hh < .028)))
        depth = np.clip((hh-line)/.03, 0, 1); nh = _normals(V, B); hv = V+nh*((.001+.006*depth)*m)[:, None]; fH = m[B].all(1) & (depth[B].min(1) > .55); br = np.maximum(br, depth**.7*m*.97); s.add(hv, B[fH], _hairm(k % 6))
        s.strands(V, nh, B[m[B].all(1)], hh, line, hc, k, fem)
        if fem:
            c = np.array([hc[0]-.1, 0, hc[2]-.0]); s.blob(c, (.032, .036, .036), _hairm(k % 6), 'head', k)
        s.add(V, B[fB], sk, P_['U_body'][fB], [('hair', np.clip(br*1.3, 0, .9))])
        if officer:
            for q in (-1, 1): s.blob(J['sh_l']*np.array([1, q, 1])+np.array([-.005, -q*.045, .055]), (.022, .042, .006), M('10151f', .6), 'spine', 0)
            s.blob(np.array([J['neck'][0]+.115, .07, J['neck'][2]-.17]), (.004, .022, .027), M('c9a94a', .3, .9), 'spine', 0)
        for q in 'lr': s.shoe(V, dom, q, M('15130f' if officer else ['e4e1da', '2a2320', '3b3f45', '5a3a26'][k % 4], .5), M('1a1a1b' if officer or k % 2 else 'd9d5cc', .7))
        s._k = None; s.pose()
    def add(s, v, F, mt, uv=None, attrs=(), mi=None): s.parts.append(Part(v, W_, F, mt, s.root, uv, attrs, mi))
    def raw(s, v, F, mt, j): q = Part.__new__(Part); w = np.zeros((len(v), len(JN)), 'f4'); w[:, JI[j]] = 1; Part.__init__(q, np.array(v, 'f4'), w, np.array(F), mt, s.root); s.parts.append(q)
    def strands(s, V, nh, F, hh, line, hc, k, fem):
        """thousands of thin hair ribbons, short and combed back for men, drawn to a bun for women"""
        rg = np.random.default_rng(k); ar = np.linalg.norm(np.cross(V[F[:, 2]]-V[F[:, 0]], V[F[:, 3]]-V[F[:, 1]]), axis=1); N = 11000; f = rg.choice(len(F), N, p=ar/ar.sum()); a, b = rg.random((2, N, 1)); q = V[F[f]]; p = (q[:, 0]*(1-a)+q[:, 1]*a)*(1-b)+(q[:, 3]*(1-a)+q[:, 2]*a)*b; n = nh[F[f]].mean(1); n /= np.linalg.norm(n, axis=1, keepdims=True)
        de = np.interp((hh-line)[F[f]].mean(1), [0, .012, .04, .08], [.1, .5, .8, 1.]); keep = rg.random(N) < np.clip(de*1.5, 0, 1); p, n, de = p[keep], n[keep], de[keep]; N = len(p); t = np.linspace(0, 1, 5)[None, :, None]; jit = rg.normal(0, .13, (N, 3))
        if fem:
            c = np.array([hc[0]-.1, 0, hc[2]]); d = c-p; dist = np.linalg.norm(d, axis=1, keepdims=True); d /= dist; d -= n*(d*n).sum(1, keepdims=True); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); d += jit*.18; L = np.minimum(dist, .06)[:, None]; pt = p[:, None]+n[:, None]*(.002+.007*np.minimum(1, t*2.5)*de[:, None, None])+d[:, None]*t*L-n[:, None]*(t*L)**2*4.2
        else:
            side = np.clip(1-n[:, 2:3]*1.3, 0, 1); fl = np.array([[-.75, .25*(1 if k % 2 else -1), 0]])*(1-side)+np.array([[-.45, 0, -.9]])*side; d = n*(.42-.2*side)+fl*.75+jit; d /= np.linalg.norm(d, axis=1, keepdims=True); L = ((.012+.026*(1-side[:, 0]))*(.35+.65*de)*rg.uniform(.75, 1.2, N))[:, None, None]; pt = p[:, None]+n[:, None]*.002+d[:, None]*t*L+np.array([0, 0, -1])*(t*L)**2*7+fl[:, None]*(t*L)**2*8
        w = np.cross(d, n); w /= np.maximum(np.linalg.norm(w, axis=1, keepdims=True), 1e-6); hw = (.0007*np.array([1, 1, .9, .7, .15]))[None, :, None]; v = np.stack([pt-w[:, None]*hw, pt+w[:, None]*hw], 2).reshape(-1, 3); i = (np.arange(N)[:, None]*10+np.arange(4)[None]*2).reshape(-1, 1); s.raw(v, (i+np.array([[0, 1, 3, 2]])).tolist(), _strandm(k % 6), 'head')
        hi = s.parts[-1]; m = min(N, 3400); q = pt[:m, [0, 2, 4]]; hw = (.0013*np.array([1, .95, .35]))[None, :, None]; v = np.stack([q-w[:m, None]*hw, q+w[:m, None]*hw], 2).reshape(-1, 3); i = (np.arange(m)[:, None]*6+np.arange(2)[None]*2).reshape(-1, 1); s.raw(v, (i+np.array([[0, 1, 3, 2]])).tolist(), _strandm(k % 6), 'head'); HAIRS.append((hi.o, s.parts[-1].o, s))
    def blob(s, c, r, mt, j, seed):
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=1); v = [np.array(x.co)*r*(1+(.08*MN.noise(x.co*3+Vector((seed, 0, 0))) if seed else 0))+c for x in bm.verts]; F = [[x.index for x in f.verts] for f in bm.faces]; F = [f if len(f) == 4 else f+[f[-1]] for f in F]; bm.free(); s.raw(v, F, mt, j)
    def shoe(s, V, dom, q, mt, sole):
        P = V[np.unique(P_['F_body'])]; dd = dom[np.unique(P_['F_body'])]; P = P[(dd == JI['ft_'+q]) & (P[:, 2] < .1)]; x0, x1 = P[:, 0].min()-.008, P[:, 0].max()+.014; mid = P[:, 1].mean(); rows = []; n = 16; N = 22; F = []; v = []; ax = np.linspace(x0, x1, N)
        ex = J_ = s.J['kn_'+q]
        for i, x in enumerate(ax):
            u = i/(N-1); S = P[np.abs(P[:, 0]-x) < .018]; S = S if len(S) else P[np.argsort(np.abs(P[:, 0]-x))[:12]]; c = (S[:, 1].min()+S[:, 1].max())/2; hw = (S[:, 1].max()-S[:, 1].min())/2+.007; e = min(1, math.sqrt(max(0, 1-(max(0, abs(u-.5)-.36)/.14)**2))*.98+.02); hw = max(.004, max(hw, .034)*e); ht = max(.02, (S[:, 2].max()+.006)*(.35+.65*e)); ht = min(ht, .098)
            for j in range(n): a = 2*math.pi*j/n; cs, sn = math.cos(a), math.sin(a); v.append((x, c+hw*math.copysign(abs(cs)**.7, cs), .02+(ht-.02)*max(0, sn)**.8 if sn > 0 else .02-.004*abs(sn)))
        for i in range(N-1):
            for j in range(n): F.append([i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j])
        for i in (0, N-1): b = i*n; F += [[b+j, b+(j+1) % n, b+n//2, b+n//2] for j in range(n)]
        F = [f for f in F if len(set(f)) > 2]; s.raw(v, F, mt, 'ft_'+q); v = np.array(v); w = v.copy(); c = np.array([v[:, 0].mean(), v[:, 1].mean(), 0]); w[:, :2] = c[:2]+(w[:, :2]-c[:2])*1.05; w[:, 2] = np.where(v[:, 2] > .021, .024, .0); s.raw(w, F, sole, 'ft_'+q)
    def pose(s, kind='stand', ph=0., look=0., k=1.):
        key = (kind, round(ph, 3), round(look, 3), round(k, 3))
        if key == getattr(s, '_k', 0): return s
        kit.Person.pose(s, kind, ph, look, k); s._k = key
        if hasattr(s, 'parts'): s.skin()
        return s
    def skin(s):
        J = s.J; Rm = lambda e: np.array(e.rotation_euler.to_matrix()); A = {}; H = J['hip']+np.array([0, 0, s.hip.location.z-.92]); Rs = Rm(s.sp); Rn = Rs@Rm(s.neck); f = {}
        def al(a, b, t=(0, 0, -1)): return np.array(Vector(J[b]-J[a]).normalized().rotation_difference(Vector(t)).to_matrix())
        up = lambda R_, base, a, b: base+R_@(J[b]-J[a])
        f['pelvis'] = (np.eye(3), J['hip'], H); f['spine'] = (Rs, J['hip'], H); Pn = up(Rs, H, 'hip', 'neck'); f['neck'] = (Rs@np.array(Euler((0, 0, s.neck.rotation_euler.z*.4)).to_matrix()), J['neck'], Pn); Ph = up(Rs, Pn, 'neck', 'head'); f['head'] = (Rn, J['head'], Ph)
        for i, q in enumerate('rl'):
            Ps = up(Rs, H, 'hip', 'sh_'+q); Ru = Rs@Rm(s.sh[i]); a = Ru@al('sh_'+q, 'el_'+q); f['ua_'+q] = (a, J['sh_'+q], Ps); Pe = up(a, Ps, 'sh_'+q, 'el_'+q); b = Ru@Rm(s.el[i])@al('el_'+q, 'wr_'+q); f['la_'+q] = (b, J['el_'+q], Pe); Pw = up(b, Pe, 'el_'+q, 'wr_'+q); f['hand_'+q] = (b, J['wr_'+q], Pw)
            Pt = H+(J['th_'+q]-J['hip']); Rt = Rm(s.th[i]); a = Rt@al('th_'+q, 'kn_'+q, (0, .0, -1)); f['th_'+q] = (a, J['th_'+q], Pt); Pk = up(a, Pt, 'th_'+q, 'kn_'+q); Rk = Rt@Rm(s.kn[i]); b = Rk@al('kn_'+q, 'an_'+q); f['ca_'+q] = (b, J['kn_'+q], Pk); Pa = up(b, Pk, 'kn_'+q, 'an_'+q); f['ft_'+q] = (Rk, J['an_'+q], Pa)
        RR = np.stack([f[n][0] for n in JN]).astype('f4'); TT = np.stack([f[n][2]-f[n][0]@f[n][1] for n in JN]).astype('f4')
        for p in s.parts: v = np.einsum('vj,jab,vb->va', p.w, RR, p.v, optimize=True)+p.w@TT; p.me.vertices.foreach_set('co', v.ravel()); p.me.update()
sets.Person = kit.Person2 = Person
