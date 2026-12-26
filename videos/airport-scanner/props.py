"""Realistic studio, table props, slabs, lamp, case, radio, car. Imported by worlds.py after human.py."""
from human import *
from real import folded, sneaker, GLASSY, GLOSS, wedge_cheese
from real import _mats, _tex, _n1, _tone
from mathutils import noise as MN
def CONC(c='828b93', c2='78818a', rough=.36):
    k = ('conc', c, c2)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; t = m.node_tree; L = t.links.new; p = t.nodes['Principled BSDF']; g = _n1(t, 'NewGeometry')
    a = _n1(t, 'TexNoise'); a.inputs['Scale'].default_value = .9; a.inputs['Detail'].default_value = 8; a.inputs['Roughness'].default_value = .62; L(g.outputs['Position'], a.inputs['Vector']); r = _n1(t, 'MapRange'); r.inputs['From Min'].default_value = .35; r.inputs['From Max'].default_value = .68; L(a.outputs[0], r.inputs[0])
    x = _n1(t, 'Mix', data_type='RGBA'); x.inputs['A'].default_value = (*srgb(c), 1); x.inputs['B'].default_value = (*srgb(c2), 1); L(r.outputs[0], x.inputs['Factor']); L(x.outputs['Result'], p.inputs['Base Color'])
    q = _n1(t, 'MapRange'); q.inputs['To Min'].default_value = rough*.8; q.inputs['To Max'].default_value = rough*1.5; L(r.outputs[0], q.inputs[0]); L(q.outputs[0], p.inputs['Roughness']); p.inputs['Specular IOR Level'].default_value = .4; _mats[k] = m; return m
def studio(n):
    """concrete floor that curves up into a softly lit grey wall"""
    def f(bm):
        P = [(-16, 0), (6.5, 0)]+[(6.5+3*math.sin(a), 3-3*math.cos(a)) for a in [i*math.pi/2/14 for i in range(1, 15)]]+[(9.5, 14)]; R_ = [[bm.verts.new((x, y, z)) for x in (-34, 34)] for y, z in P]
        for a, b in zip(R_, R_[1:]): bm.faces.new([a[0], a[1], b[1], b[0]])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        if sum(q.normal.z for q in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    ob(mesh('cyc', f), CONC()); noshadow(box((0, -17, 5), (60, .2, 16), M('3a3f45', .9), 0))
def lamp(p):
    e = empty(p); br = M('a98a55', .3, .9); lathe([(0, 0), (.15, 0), (.155, .012), (.15, .024), (.03, .034), (.014, .06), (.012, .62), (0, .62)], br, parent=e, n=48)
    lathe([(.13, .17), (.235, -.11), (.231, -.11), (.126, .17)], M('e9dcc0', .9, emi=.35), (0, 0, .74), parent=e, n=56); [lathe([(r-.003, z-.006), (r+.002, z-.006), (r+.002, z+.006), (r-.003, z+.006)], M('b9a67f', .8), (0, 0, .74), parent=e, n=56) for r, z in ((.131, .166), (.235, -.104))]
    ball((0, 0, .7), .045, M('fff0c8', .5, emi=9), e, (1, 1, 1.25)); return e
def drape(c, w=1.5, h=1.5, seed=3):
    def f(bm):
        N = 70; V = [[None]*(N+1) for _ in range(N+1)]
        for i in range(N+1):
            for j in range(N+1):
                x = (i/N-.5)*w; z = (j/N-.5)*h; k = 1-.55*j/N; V[i][j] = bm.verts.new((.028*k*math.sin(x*15+.8*MN.noise(Vector((x*2, z*1.5, seed)))*3)+.02*MN.noise(Vector((x*5, z*3, seed+4))), x, z))
        for i in range(N):
            for j in range(N): bm.faces.new([V[i][j], V[i+1][j], V[i+1][j+1], V[i][j+1]])
        g = bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=.012); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return ob(mesh(('drape', w, h, seed), f), M(c, .92))
def slab(n):
    e = empty((0, 0, 1.2)); dk = M('2b2e33', .4)
    if n == 'cloth':
        o = drape('4f6f8f'); o.parent = e; cyl((0, 0, .76), .016, 1.66, M('b9bdc2', .28, .9), (math.pi/2, 0, 0), e)
        for q in (-1, 1): cyl((0, q*.82, -.2), .016, 1.95, M('b9bdc2', .28, .9), parent=e); cyl((0, q*.82, -1.18), .1, .03, dk, parent=e, bev=.006)
        return e
    if n == 'plastic': box((0, 0, 0), (.09, 1.5, 1.5), M('9fc7bd', .18, a=.62, spec=.7), .018, parent=e, seg=4)
    elif n == 'skin':
        m = M('e2ab85', .5); box((0, 0, 0), (.16, 1.5, 1.5), m, .06, parent=e, seg=6)
    elif n == 'wood': box((0, 0, 0), (.22, 1.5, 1.5), M('b98650', .55), .008, parent=e, seg=3)
    else:
        box((0, 0, 0), (.22, 1.5, 1.5), M('9aa1a8', .3, .95), .012, parent=e, seg=3); [cyl((q*.112, y, z), .035, .016, M('7d838a', .3, .95), (0, math.pi/2, 0), e, n=6) for q in (-1, 1) for y in (-.62, .62) for z in (-.62, .62)]
    box((0, 0, -.86), (.3, .5, .24), dk, .012, parent=e); box((0, 0, -1.08), (.1, .2, .24), dk, .008, parent=e); box((0, 0, -1.19), (.5, .9, .03), dk, .01, parent=e); return e
def cheese(p, parent=None, s=3., rz=0.): e = wedge_cheese(parent); e.location = Vector(p)+Vector((0, 0, .0305*s)); e.scale = (s, s, s); e.rotation_euler.z = rz; return e
def bolt(p, parent=None):
    """big hex bolt standing on its head, with a real thread"""
    e = empty(p, parent); st = M('9aa1a8', .28, .95); cyl((0, 0, .04), .125, .08, st, parent=e, n=6, bev=.006); cyl((0, 0, .086), .098, .012, st, parent=e, n=48)
    pr = [(.062, .09), (.062, .15)]; z = .15
    while z < .37: pr += [(.054, z+.004), (.066, z+.0115)]; z += .015
    lathe(pr+[(.05, z+.008), (0, z+.008)], st, parent=e, n=48); return e
def can(p, parent=None):
    al = M('b9bec4', .24, .95); e = empty(p, parent); o = lathe([(0, .006), (.045, .006), (.048, 0), (.052, .002), (.066, .02), (.066, .19), (.053, .214), (.053, .222), (.050, .222), (.047, .212), (0, .212)], al, (0, 0, 0), parent=e, n=56); lathe([(.008, .2125), (.013, .2125), (.013, .2145), (.008, .2145), (.008, .2125)], al, (0, -.012, 0), parent=o, n=24); return e, o
def jar(p, c, lid, par=None):
    c = {'9a6430': '8a4f1c'}.get(c, c); e = empty(p, par); lathe([(0, .004), (.092, .004), (.1, .012), (.102, .03), (.102, .19), (.082, .222), (0, .222)], M(c, .35), parent=e, n=56); lathe([(0, 0), (.1, 0), (.108, .01), (.11, .03), (.11, .195), (.088, .23), (.088, .245)], GLASSY('eaf0f0', .07), parent=e, n=56)
    lathe([(.111, .055), (.111, .165)], M('efe6cf', .7), parent=e, n=56); lathe([(.1115, .1), (.1115, .125)], M('a8422f', .6), parent=e, n=56); lathe([(0, .285), (.088, .285), (.094, .279), (.094, .236), (.09, .236)], M(lid, .4), parent=e, n=56); [box((.0945*math.cos(a), .0945*math.sin(a), .258), (.004, .004, .038), M(lid, .4), .001, (0, 0, a), e) for a in [i*2*math.pi/44 for i in range(44)]]; return e
def choc(e):
    m = M('4a2615', .28)
    for i in range(5):
        for j in range(3): box((-.2+i*.1, -.1+j*.1, .05), (.094, .094, .046), m, .017, parent=e, seg=3); box((-.2+i*.1, -.1+j*.1, .074), (.05, .05, .004), m, .0018, parent=e)
    box((0, 0, .022), (.5, .3, .034), m, .008, parent=e)
def block(e):
    box((0, 0, .09), (.34, .2, .18), M('d9cfb4', .7), .028, parent=e, seg=5); box((0, 0, .09), (.1, .206, .186), M('9b9f9f', .45), .028, parent=e, seg=5)
def pills(e):
    lathe([(0, 0), (.07, 0), (.075, .006), (.075, .19), (.066, .2), (.066, .205)], GLASSY('e07a22', .72), parent=e, n=48); lathe([(0, .25), (.074, .25), (.08, .244), (.08, .2), (.07, .2)], M('eceef0', .4), parent=e, n=48); [box((.0805*math.cos(a), .0805*math.sin(a), .223), (.003, .003, .04), M('dfe2e5', .4), 0, (0, 0, a), e) for a in [i*2*math.pi/40 for i in range(40)]]
    lathe([(.0758, .04), (.0758, .16)], M('f2f1ec', .7), parent=e, n=40, a0=-math.pi*.95, a1=-math.pi*.05); [box((0, -.0762, .06+.018*i), (.09-.02*(i % 3), .0008, .005), M('6b7078', .8), 0, parent=e) for i in range(5)]
    for i in range(4):
        x, y, a = [(-.15, -.14, .4), (-.09, -.18, 1.3), (-.03, -.15, 2.2), (.05, -.17, .1)][i]; q = empty((x, y, .0125), e); q.rotation_euler.z = a; c = ['c43c34', 'e9e4d8'] if i % 2 else ['2f5f9c', 'e9e4d8']
        for k, cc in zip((-1, 1), c): lathe([(0, .026), (.007, .0235), (.0115, .016), (.0125, .009), (.0125, 0)], M(cc, .25), rot=(0, k*math.pi/2, 0), parent=q, n=24)
def apple(p, r, parent=None):
    e = empty(p, parent); lathe([(0, -.8*r), (.2*r, -.9*r), (.5*r, -.82*r), (.85*r, -.4*r), (r, .12*r), (.9*r, .55*r), (.6*r, .83*r), (.3*r, .84*r), (.1*r, .7*r), (0, .62*r)], M('a3201c', .25), parent=e, n=40); tube([(0, 0, .65*r), (.03*r, 0, .95*r), (.12*r, 0, 1.2*r)], .035*r, M('4a3320', .8), e); return e
def phone(p, w, h, parent=None):
    """standing smartphone with a lit home screen, face towards -y"""
    e = empty(p, parent); d = .11*w; box((0, 0, 0), (w, d, h), M('3a3d42', .28, .9), d*.45, parent=e, seg=5); box((0, -d*.5, 0), (w*.965, d*.06, h*.98), GLOSS('050608'), d*.02, parent=e); noshadow(box((0, -d*.54, 0), (w*.92, d*.03, h*.94), M('1f3f63', .3, emi=.55), d*.01, parent=e)); C = ['4fa3e0', 'e0a63a', '58b368', 'c85d8a', 'e9edf2', '7a5bb0', 'd9534f', '3b9d8f']
    for i in range(16): noshadow(box(((i % 4-1.5)*w*.215, -d*.57, h*(.16-.13*(i//4))), (w*.145, d*.02, w*.145), M(C[(i*5+i//4) % 8], .4, emi=.6), w*.004, parent=e))
    noshadow(box((0, -d*.57, h*.32), (w*.5, d*.02, h*.05), M('ffffff', .4, emi=.8), 0, parent=e)); return e
def leather(c):
    r_ = [int(c[i:i+2], 16) for i in (0, 2, 4)]; g_ = sum(r_)/3; c = ''.join('%02x' % int((g_+(x-g_)*.62)*.8) for x in r_); m = M(c, .52); k = ('leather', c)
    if k in _mats: return _mats[k]
    m = m.copy(); t = m.node_tree; p = t.nodes['Principled BSDF']; L = t.links.new; tc = _n1(t, 'TexCoord'); v = _n1(t, 'TexVoronoi'); v.inputs['Scale'].default_value = 170; L(tc.outputs['Object'], v.inputs['Vector']); b = _n1(t, 'Bump'); b.inputs['Strength'].default_value = .3; b.inputs['Distance'].default_value = .002; L(v.outputs['Distance'], b.inputs['Height']); L(b.outputs[0], p.inputs['Normal']); _mats[k] = m; return m
def case(p, par=None, col='6b4427', s=1.):
    """old hard suitcase: leather grain, stitched edge, brass locks, corner caps"""
    e = empty(p, par); e.scale = (s, s, s); mt = leather(col); br = M('a98a55', .3, .9); dk = M('2a1c12', .6); box((0, 0, 0), (.62, .22, .46), mt, .045, parent=e, seg=6)
    for y in (-.012, .012): box((0, y, 0), (.626, .014, .466), M('8f8468', .35, .9), .005, parent=e)
    box((0, 0, 0), (.623, .012, .463), dk, .004, parent=e); tube([(-.075, 0, .232), (-.072, 0, .262), (-.05, 0, .278), (.05, 0, .278), (.072, 0, .262), (.075, 0, .232)], .0115, dk, e); [box((q*.075, 0, .235), (.035, .04, .012), br, .003, parent=e) for q in (-1, 1)]
    for x in (-.18, .18): box((x, -.028, .234), (.055, .05, .008), br, .003, parent=e); box((x, -.034, .24), (.026, .03, .008), br, .003, parent=e)
    for x in (-1, 1):
        for z in (-1, 1):
            for y in (-1, 1): box((x*.283, y*.0905, z*.203), (.066, .046, .066), M('4a2d1a', .5), .02, parent=e, seg=5)
    return e
def radio(e):
    """1980s radio cassette player, lying on its back; first child is the shell"""
    bd = M('2b2d31', .42); si = M('9a9fa5', .3, .8); lt = M('c4c8cc', .35); box((0, 0, 0), (.3, .2, .07), bd, .012, parent=e, seg=5)
    for q in (-1, 1):
        lathe([(.052, 0), (.058, 0), (.058, .006), (.052, .006), (.052, 0)], si, (q*.095, -.02, .035), parent=e, n=48); cyl((q*.095, -.02, .036), .052, .004, M('121316', .8), parent=e)
        for i in range(1, 6):
            for j in range(i*6): a = j*2*math.pi/(i*6); ball((q*.095+.0092*i*math.cos(a), -.02+.0092*i*math.sin(a), .0385), .0018, M('5a5e64', .4, .8), e, n=6)
        lathe([(0, .004), (.016, .002), (.02, 0)], M('3b3e44', .5), (q*.095, -.02, .038), parent=e, n=24)
    box((0, -.018, .036), (.076, .1, .005), si, .002, parent=e); box((0, -.012, .0385), (.066, .058, .003), GLOSS('15181c'), .001, parent=e)
    for q in (-1, 1): lathe([(.006, 0), (.0095, 0), (.0095, .0012), (.006, .0012), (.006, 0)], lt, (q*.017, -.012, .0402), parent=e, n=20)
    box((0, .068, .036), (.25, .026, .004), M('d8d4c4', .5), .001, parent=e); [box((-.115+i*.01, .068+(.004 if i % 4 else .001), .0382), (.0008, .008 if i % 4 else .014, .0004), M('2a2c30', .6), 0, parent=e) for i in range(24)]; box((.035, .068, .0385), (.0016, .022, .001), M('c0392b', .4), 0, parent=e)
    [box((-.075+i*.03, -.088, .037), (.026, .013, .008), lt if i else M('b3332b', .4), .002, parent=e, seg=3) for i in range(6)]
    for x in (.128,): cyl((x, .045, .036), .011, .008, si, parent=e, n=32, bev=.001)
    tube([(-.13, .096, .03), (.12, .096, .03)], .0032, si, e); tube([(-.14, .1, -.01), (-.14, .125, -.01), (-.125, .135, -.01), (.125, .135, -.01), (.14, .125, -.01), (.14, .1, -.01)], .006, bd, e); [noshadow(o) for o in e.children[1:]]
def car(p, rz):
    """compact hatchback built from smooth cross-sections; nose towards +x, about 2 m long as a scale model"""
    e = empty(p); e.rotation_euler.z = rz; pt = M('8e1f1b', .24); pt = pt.copy(); q = pt.node_tree.nodes['Principled BSDF']; q.inputs['Coat Weight'].default_value = 1; q.inputs['Coat Roughness'].default_value = .04; gl = GLOSS('0b0e12'); bk = M('15171a', .6); ch = M('b9bdc2', .2, .95)
    from real import np_interp as I
    X = [-1, -.97, -.9, -.6, -.2, .2, .5, .8, .93, .99, 1.0]; ZB = [.3, .24, .2, .19, .19, .19, .19, .2, .23, .27, .32]; ZT = [.5, .56, .59, .6, .59, .575, .55, .49, .44, .39, .35]; W = [.3, .35, .385, .4, .405, .405, .4, .385, .35, .3, .24]
    def loft(n, zb, zt, w, x0, x1, sq):
        def f(bm):
            R_ = []
            for i in range(61):
                x = lerp(x0, x1, i/60); a, b, c = float(I(x, *zb)), float(I(x, *zt)), float(I(x, *w)); row = []
                for j in range(40):
                    th = 2*math.pi*j/40; cy, cz = math.cos(th), math.sin(th); y = c*math.copysign(abs(cy)**sq, cy); z = (a+b)/2+(b-a)/2*math.copysign(abs(cz)**sq, cz); y *= 1-.1*max(0, (z-(a+b)/2)/(b-a)*2); row.append(bm.verts.new((x, y, z)))
                R_.append(row)
            for a, b in zip(R_, R_[1:]): [bm.faces.new([a[j], b[j], b[(j+1) % 40], a[(j+1) % 40]]) for j in range(40)]
            bm.faces.new(R_[0]); bm.faces.new(R_[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        return ob(mesh(('car', n), f), pt if n != 'g' else gl, parent=e)
    loft('b', (X, ZB), (X, ZT), (X, W), -1, 1, .55); CX = [-.93, -.75, -.4, 0, .25, .55]; loft('g', (CX, [.5]*6), (CX, [.6, .8, .86, .845, .77, .54]), (CX, [.3, .33, .34, .34, .335, .3]), -.93, .55, .6)
    RX_ = [-.8, -.6, -.4, 0, .16]; loft('r', (RX_, [.8, .825, .835, .825, .79]), (RX_, [.81, .855, .872, .86, .805]), (RX_, [.2, .27, .285, .28, .22]), -.8, .16, .7)
    for q in (-1, 1):
        def gp(x, th, o=1.0):          # a point on the glass cabin skin, so the pillars always lie on it
            a, b, c = .5, float(I(x, CX, [.6, .8, .86, .845, .77, .54])), float(I(x, CX, [.3, .33, .34, .34, .335, .3])); cy, cz = math.cos(th)**.6, math.copysign(abs(math.sin(th))**.6, th)
            z = (a+b)/2+(b-a)/2*cz; return (x, q*c*cy*(1-.1*max(0, (z-(a+b)/2)/(b-a)*2))*o, z)
        for x0, x1 in ((-.2, -.23), (-.62, -.66)): tube([gp(lerp(x0, x1, i/12), -.5+1.45*i/12) for i in range(13)], .016, pt, e)
        tube([gp(lerp(.53, .14, i/10), .8) for i in range(11)], .018, pt, e); box((.32, q*.42, .62), (.07, .07, .05), pt, .02, parent=e, seg=4); box((-.3, q*.404, .5), (.09, .012, .016), ch, .004, parent=e); box((0, q*.395, .245), (1.0, .03, .05), bk, .01, parent=e)
        noshadow(box((.93, q*.25, .42), (.07, .13, .055), M('fff4dc', .2, emi=.9), .02, (0, 0, -q*.45), e, 4)); noshadow(box((-.965, q*.28, .5), (.05, .1, .07), M('b31217', .2, emi=.5), .015, parent=e))
        for x in (-.6, .6):
            cyl((x, q*.372, .2), .215, .09, bk, (math.pi/2, 0, 0), e, n=48); lathe([(.105, -.055), (.17, -.06), (.186, -.045), (.19, 0), (.186, .045), (.17, .06), (.105, .055)], M('1b1c1f', .8), (x, q*.375, .19), (math.pi/2, 0, 0), e, 48); cyl((x, q*.375, .19), .11, .09, M('2a2c30', .4), (math.pi/2, 0, 0), e, n=40)
            for i in range(5): a = i*2*math.pi/5; box((x+.055*math.cos(a), q*.427, .19+.055*math.sin(a)), (.1, .012, .03), ch, .005, (0, -a, 0), e)
            lathe([(.1, -.006), (.112, -.006), (.112, .006), (.1, .006), (.1, -.006)], ch, (x, q*.427, .19), (math.pi/2, 0, 0), e, 48); cyl((x, q*.432, .19), .024, .014, ch, (math.pi/2, 0, 0), e)
    box((.985, 0, .33), (.03, .34, .06), bk, .01, parent=e); box((1.0, 0, .3), (.012, .16, .04), M('dfe3e6', .5), .003, parent=e); return e
def ctdetail(r, front):
    """seams, vents, status light, control panel and warning plate on the CT housing"""
    dk = M('24272b', .6)
    for x in (-.35, .35): box((x, -.6865, .72), (.005, .003, .74), dk, 0, parent=front)
    [box((.7, -.6868, .56+i*.032), (.42, .004, .012), dk, 0, parent=front) for i in range(9)]; box((-.7, -.692, .8), (.24, .014, .2), M('1a1c20', .35), .008, parent=front); noshadow(box((-.7, -.7, .825), (.19, .003, .1), M('2f6f9f', .3, emi=.55), 0, parent=front)); [cyl((-.77+i*.045, -.7, .735), .011, .008, M(['3fae5a', 'd9a93a', 'c0332b'][i], .4, emi=.7), (math.pi/2, 0, 0), front) for i in range(3)]
    box((0, -.688, .88), (.16, .005, .16), M('d9a93a', .5), .004, parent=front); poly([(-.045, -.6915, .845), (.045, -.6915, .845), (0, -.6915, .925)], dk, front)
    for x in (-1.0, -.39, -.31, .31, .39, 1.0):
        for z in (.48, 1.12): cyl((x, -.687, z), .009, .006, M('7d838a', .3, .9), (math.pi/2, 0, 0), front, n=16)
    box((0, -.652, .06), (2.02, .01, .1), dk, .003, parent=r); badge((-.93, 1.25), .09, -.698, front)
import sets
sets.CTD = ctdetail
