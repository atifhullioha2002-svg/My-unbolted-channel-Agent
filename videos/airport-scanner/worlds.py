from sets import *
from real import *
from human import *
class G: pass
def floor(n, mt, size=30, z=0): return ob(mesh(n+str(size), lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=size)), mt, (0, 0, z))
HALLF = lambda: TILE('c4c8cb', '9ba2a8', 1.2, .28)
def WIPE(a, b, name):
    """screen that changes from picture a to picture b; G.<name>(k) moves the edge"""
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = t.nodes.new; L = t.links.new
    A, B = N('ShaderNodeTexImage'), N('ShaderNodeTexImage'); A.image = bpy.data.images.load(f'{HERE}/{a}'); B.image = bpy.data.images.load(f'{HERE}/{b}')
    uv = N('ShaderNodeUVMap'); s = N('ShaderNodeSeparateXYZ'); L(uv.outputs[0], s.inputs[0]); c = N('ShaderNodeMath'); c.operation = 'LESS_THAN'; L(s.outputs[0], c.inputs[0]); mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'
    L(c.outputs[0], mx.inputs['Factor']); L(A.outputs[0], mx.inputs['A']); L(B.outputs[0], mx.inputs['B']); e = N('ShaderNodeEmission'); o = N('ShaderNodeOutputMaterial'); L(mx.outputs['Result'], e.inputs[0]); L(e.outputs[0], o.inputs[0])
    setattr(G, name, lambda k: setattr(c.inputs[1], 'default_value', k)); return m
def screen(p, w, mt, rot=(0, 0, 0), h=None, frame=True):
    h = h or w*9/16; e = empty(p); e.rotation_euler = rot
    if frame: box((0, .03, 0), (w+.06, .05, h+.06), '15181d', .015, parent=e)
    noshadow(ob(mesh(('scr', w, h), lambda bm: _scr_(bm, w, h)), mt if not isinstance(mt, str) else IMG(mt), (0, 0, 0), parent=e)); return e
import sets; _scr_ = sets._scr
# ---- main hall: two classic lanes, officers, queue
def b_hall():
    with world('hall'):
        hall_shell(); s = G.s = Scanner(); G.s2 = Scanner(accent='1ea0a8'); G.s2.root.location = (0, 3.7, 0); G.s2.bagx(9)
        G.b = Bag(); G.b2 = Bag(col='3b9d8f').at((1.95, 3.7, .835)); G.q = [Person(i, (-3.6-i*.85, -1.25+.12*(i % 2), 0), 0) for i in range(6)]
        for i, c in enumerate(['2f6fb5', 'e0a63a', '4a4f59', '7a5bb0', '3b9d8f', '27303c']): b = Bag(col=c); b.root.location = (-4.0-i*.85, -1.7, .3); b.root.rotation_euler = (0, -math.pi/2, 0)
        for i in range(5): Person(i+2, (-3.7-i*.9, 2.4+.1*(i % 2), 0), 0)
        G.op = Person(1, (.55, 1.32, 0), -math.pi/2+.35, officer=True); G.of2 = Person(4, (2.9, -1.0, 0), math.pi-.3, officer=True); Person(5, (.55, 5.1, 0), -math.pi/2, officer=True)
        G.pax = Person(0, (-2.2, -.78, 0), math.pi/2)
        rope(-3.3, -2.1, -5.4, -2.1); rope(-5.4, -2.1, -7.5, -2.1); rope(-3.3, 1.7, -5.4, 1.7)
        with_desk((1.05, .78, 0)); G.gate = arch((2.4, -2.4, 0))
def with_desk(p, img='x_top.jpg'):
    x, y, z = p; box((x, y, .78), (.9, .5, .04), WH, .01)
    for q in (-1, 1): box((x+q*.4, y, .39), (.05, .4, .78), M(ST, .35, .6), .01)
    monitor((x-.0, y-.08, 1.2), img, yaw=math.pi, w=.62)
def arch(p):
    e = empty(p)
    for q in (-1, 1): box((0, q*.46, 1.05), (.5, .12, 2.1), 'dfe4e8', .03, parent=e); box((0, q*.395, 1.05), (.4, .012, 1.9), '2c6fb5', 0, parent=e)
    box((0, 0, 2.16), (.5, 1.04, .22), 'dfe4e8', .03, parent=e); return e
BUILD['hall'] = b_hall
# ---- machine alone on the hall floor, all cut views
def b_mach():
    with world('mach'):
        floor('mf', HALLF()); G.m = Scanner(); G.mb = Bag(); G.gb = Bag(ghostly=True); G.gi = items(False, G.gb.root); G.ray = []
        for i in range(12): G.ray.append(noshadow(tube([(0, 0, 0), (0, 0, 1)], .004, M('ff8a3c', .5, emi=3))))
        for y in (7,): noshadow(box((0, y+4, 3), (60, .3, 6), 'dfe3e6', 0))
BUILD['mach'] = b_mach
def b_open():
    with world('open'): box((0, 0, -.14), (7, 7, .06), M('6f7479', .4), 0); G.ob = Bag(full=True)
BUILD['open'] = b_open
# ---- big picture wall
def b_pic():
    with world('pic'): floor('pf', M('1a2438', .5), 20, -1.15); noshadow(box((0, 3.2, 1), (30, .2, 8), M('1f2c46', .8), 0)); G.pic = screen((0, 0, .08), 3.2, WIPE('x_top_gray.jpg', 'x_top.jpg', 'wipe'))
BUILD['pic'] = b_pic
# ---- navy diagram room with floor grid
def navy(n):
    floor('nf'+n, TILE('1d2a45', '2c3f63', 1, .6, .02), 30); noshadow(box((0, 11, 5), (60, .2, 16), M('1b2740', .9), 0)); [noshadow(box((q*17, 0, 5), (.2, 40, 16), M('1b2740', .9), 0)) for q in (-1, 1)]; noshadow(box((0, -17, 5), (60, .2, 16), M('1b2740', .9), 0))
def nl(): light(d=(-.5, -.6, .8), e=3.6, amb=.55)
def wave(o, x0, x1, y, z, lam, amp, ph, n=160, axis='z'):
    pts = o.data.splines[0].points
    for i, q in enumerate(pts): x = lerp(x0, x1, i/(len(pts)-1)); a = amp*math.sin(2*math.pi*x/lam-ph); q.co = (x, y+(a if axis == 'y' else 0), z+(a if axis == 'z' else 0), 1)
def mkwave(c, r=.018, n=260): return noshadow(tube([(i*.01, 0, 0) for i in range(n)], r, M(c, .5, emi=2.6)))
def lamp(p):
    e = empty(p); cyl((0, 0, .02), .16, .04, '2c6fb5', parent=e); cyl((0, 0, .32), .02, .6, M(ST, .3, .8), parent=e); lathe([(.13, .16), (.24, -.1), (.232, -.1), (.122, .16)], M('f2c14a', .5), (0, 0, .72), parent=e); ball((0, 0, .66), .07, M('fff3c4', .5, emi=6), e); return e
def b_wave():
    with world('wave'):
        navy('w'); G.lamp = lamp((-2.6, 0, .55)); box((-2.6, 0, .275), (.7, .7, .55), '33486f', .03); G.xsrc = box((-2.6, 0, 2.15), (.5, .4, .4), M('58626e', .35, .5), .04); box((-2.6, 0, .98), (.12, .12, 1.95), '33486f', .02).location.y = .3; box((-2.32, 0, 2.15), (.06, .12, .12), M(OR, .4, emi=.8), .01)
        G.w1 = mkwave('ffd76a'); G.w2 = mkwave('ff6a2a'); G.pp = Person(2, (2.7, 0, 0), math.pi)
BUILD['wave'] = b_wave
def b_slab():
    with world('slab'):
        navy('s'); G.sl = {}
        for n, x, c, w, mt in [('cloth', -.9, '3f7fbf', .07, .95), ('plastic', 0, '66c2a5', .1, .3), ('skin', .9, 'e2ab85', .16, .6), ('wood', -.9, 'b98650', .22, .7), ('steel', .9, 'b9c3cd', .22, .3)]:
            e = empty((x, 0, 1.2)); box((0, 0, 0), (w, 1.5, 1.5), M(c, mt, .8 if n == 'steel' else 0), .03, parent=e); box((0, 0, -.98), (.08, .3, .44), '33486f', .01, parent=e); box((0, 0, -1.18), (.5, .8, .04), '33486f', .01, parent=e); G.sl[n] = e
        G.r1 = [noshadow(tube([(-1, 0, 0), (1, 0, 0)], .016, M('ff6a2a', .5, emi=2.6))) for _ in range(18)]; G.r2 = [noshadow(tube([(-1, 0, 0), (1, 0, 0)], .016, M('ffd76a', .5, emi=2.6))) for _ in range(9)]
        G.src = box((-2.9, 0, 1.2), (.5, .9, .9), M('58626e', .35, .5), .04); box((-2.9, 0, .4), (.2, .3, .8), '33486f', .02)
BUILD['slab'] = b_slab
def ray(o, a, b): p = o.data.splines[0].points; p[0].co = (*a, 1); p[-1].co = (*b, 1)
# ---- hand x-ray on a light box
def hand_bones(mt, e):
    F = [(-.33, 1.45, .55, .30, .22), (-.115, 1.55, .62, .36, .25), (.1, 1.5, .58, .33, .24), (.3, 1.32, .46, .26, .2)]
    def bone(x0, z0, x1, z1, r):
        d = Vector((x1-x0, 0, z1-z0)); L = d.length; o = lathe([(0, 0), (r*1.25, .02), (r*1.3, L*.1), (r*.75, L*.32), (r*.72, L*.66), (r*1.15, L*.92), (r*.9, L-.01), (0, L)], mt, (x0, 0, z0), parent=e, n=14); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    for x, z, a, b, c in F:
        dx = x*.18; bone(x*.62, .82, x, z, .05)
        zz = z+.04
        for i, L in enumerate((a, b, c)): bone(x+dx*i*.55, zz, x+dx*(i+1)*.55, zz+L-.04, .046-.007*i); zz += L
    bone(-.22, .75, -.55, 1.12, .055); bone(-.57, 1.15, -.78, 1.5, .05); bone(-.8, 1.53, -.93, 1.8, .043)
    for x, z in [(-.17, .72), (-.04, .74), (.09, .72), (.18, .68), (-.13, .58), (0, .58), (.12, .55)]: ball((x, 0, z), .075, mt, e, (1, .7, .9), n=12)
    bone(-.11, -.25, -.1, .48, .085); bone(.12, -.25, .1, .47, .065)
def hand_skin(mt, e, r=1.):
    def L(x0, z0, x1, z1, w): d = Vector((x1-x0, 0, z1-z0)); o = limb(d.length, w, w*.86, mt, e, (x0, 0, z0)); o.rotation_euler = (-d).to_track_quat('Z', 'Y').to_euler()
    for x, z, a, b, c in [(-.33, 1.45, .55, .30, .22), (-.115, 1.55, .62, .36, .25), (.1, 1.5, .58, .33, .24), (.3, 1.32, .46, .26, .2)]: L(x*.9, z-.25, x*1.3, z+a+b+c-.08, .1)
    L(-.2, .8, -.92, 1.78, .115); box((-.02, 0, 1.05), (.86, .22, 1.0), mt, .1, parent=e, seg=4); box((0, 0, .1), (.5, .22, 1.1), mt, .1, parent=e, seg=4)
def b_hand():
    with world('hand'):
        navy('h'); noshadow(box((0, .3, 1.5), (3.0, .1, 3.5), M('3a4a66', .5), .04)); G.film = noshadow(box((0, .24, 1.5), (2.8, .02, 3.3), M('0c1a2c', .6, emi=.25), .01)); e = empty((0, 0, .1)); hand_bones(M('eef6ff', .5, emi=.75), e); hand_skin(M('5f8fc0', .6, a=.3), e)
BUILD['hand'] = b_hand
def b_wall():
    with world('wall'):
        box((0, 0, -.05), (9, 5, .1), 'a9764a', .01); noshadow(box((0, 2.4, 2.4), (14, .2, 5.4), 'e9e2d3', 0)); G.wl = lamp((-1.9, -1.0, 0)); G.sheet = empty((0, .7, 0)); box((0, 0, .72), (.62, .006, .86), M('fbfaf5', .9), 0, parent=G.sheet); box((0, .02, .16), (.3, .12, .32), '33486f', .02, parent=G.sheet)
        G.bk = empty((1.35, .7, 0)); box((0, 0, .72), (.62, .16, .86), '8d3b52', .015, parent=G.bk); box((.012, 0, .72), (.62, .13, .83), 'f3efe2', 0, parent=G.bk); box((0, .02, .15), (.3, .2, .3), '33486f', .02, parent=G.bk)
        for i in range(3): o = noshadow(box((-.0, 2.29-i*.001, 1.35), (.85, .004, 1.15), M('8f8675', 1, a=.28), 0)); setattr(G, f'sa{i}', o); hide(o, i > 0)
        G.sb = noshadow(box((1.75, 2.29, 1.35), (.9, .004, 1.18), M('3e382e', 1, a=.8), 0))
BUILD['wall'] = b_wall
# ---- inside the x-ray tube
def b_tube():
    with world('tube'):
        navy('t'); ax = (0, math.pi/2, 0); gl = M('a8d8f0', .08, a=.16, spec=.8); e = empty((0, 0, 1.5))
        noshadow(lathe([(0, -1.9), (.28, -1.88), (.34, -1.7), (.34, -.8), (.62, -.45), (.66, 0), (.62, .45), (.34, .8), (.34, 1.7), (.28, 1.88), (0, 1.9)], gl, rot=ax, parent=e, n=40))
        for q in (-1, 1): cyl((q*1.95, 0, 0), .3, .22, M('58626e', .35, .5), ax, e); box((q*1.95, 0, -.85), (.2, .5, 1.3), '33486f', .02, parent=e)
        cyl((-1.3, 0, 0), .1, 1.1, M(ST, .3, .8), ax, e); lathe([(.1, -.1), (.24, -.02), (.26, .16), (.2, .16), (.16, .0), (0, 0)], M('8d97a3', .3, .8), (-.72, 0, 0), ax, e)
        G.fil = tube([(-.62+.0*i, .11*math.cos(i*.9)*.35, -.12+.24*i/30) for i in range(31)], .014, M('ff9a3c', .5, emi=6), e); G.filc = tube([(-.62, .11*math.cos(i*.9)*.35, -.12+.24*i/30) for i in range(31)], .0135, M('6b5a50', .5), e)
        cyl((1.262, 0, 0), .16, 1.176, M('b5703a', .3, .9), ax, e); poly([(.42, -.26, -.26), (.42, .26, -.26), (.72, .26, .26), (.72, -.26, .26)], M('aeb6bf', .3, .8), e, .12); G.tgt = noshadow(ball((.52, 0, -.02), .09, M('ffb060', .5, emi=8), e, (.5, 1, 1)))
        G.el = [noshadow(ball((0, 0, 0), .026, M('5ad1ff', .5, emi=5), e, n=8)) for _ in range(46)]; rnd = random.Random(4); G.eo = [(rnd.random(), rnd.uniform(-1, 1), rnd.uniform(-1, 1)) for _ in range(46)]
        G.xr = [mkwave('ff6a2a', .014, 70) for _ in range(7)]; G.tc = e
BUILD['tube'] = b_tube
def electrons(t, k, speed=1.):
    for o, (p, a, b) in zip(G.el, G.eo):
        q = (p+t*speed) % 1; hide(o, q > k); s = 1-.55*q
        o.location = (lerp(-.58, .5, q), a*.13*s, b*.14*s-.01)
def bursts(t, k):
    for i, o in enumerate(G.xr):
        a = math.radians(-90+(i-3)*15); hide(o, k <= 0); L = 1.5*k; n = len(o.data.splines[0].points)
        for j, q in enumerate(o.data.splines[0].points): s = .12+L*j/(n-1); w = .035*math.sin(s*42-t*26); q.co = (.52+s*math.cos(a)-w*math.sin(a), -.1, 1.48+s*math.sin(a)+w*math.cos(a), 1)
# ---- slices of the picture being stacked
def b_slice():
    with world('slice'):
        navy('sl'); G.scr = []; W_ = 3.4; H_ = W_*9/16; m = IMG('x_top_gray.jpg'); N = 34; G.slm = []
        for i in range(N):
            def f(bm, i=i):
                w = W_/N; v = [bm.verts.new(p) for p in [(-w/2, 0, -H_/2), (w/2, 0, -H_/2), (w/2, 0, H_/2), (-w/2, 0, H_/2)]]; q = bm.faces.new(v); u = bm.loops.layers.uv.new()
                for l, c in zip(q.loops, [(i/N, 0), ((i+1)/N, 0), ((i+1)/N, 1), (i/N, 1)]): l[u].uv = c
            G.slm.append(noshadow(ob(mesh(('sl', i), f), m, (0, 0, 0))))
        G.slf = empty((0, .03, 1.5)); box((0, 0, 0), (W_+.08, .05, H_+.08), '15181d', .015, parent=G.slf); box((0, 0, -H_/2-.3), (.12, .1, .55), '33486f', .01, parent=G.slf); box((0, 0, -1.47), (1.1, .5, .05), '33486f', .01, parent=G.slf); G.slW = W_; G.slN = N
BUILD['slice'] = b_slice
def slices(t, k, spread=0.):
    for i, o in enumerate(G.slm): e = clamp(k*G.slN-i); hide(o, e <= 0); o.location = (-G.slW/2+(i+.5)*G.slW/G.slN*(1+spread), -.002-1.2*(1-e)**2, 1.5); o.rotation_euler.z = .9*(1-e)
# ---- same shadow, different stuff; and two energies
def b_pair():
    with world('pair'):
        navy('p'); G.pl = empty((-1.05, 0, .9)); G.mt = empty((1.05, 0, .9)); 
        for i, c in enumerate(['3f7fbf', 'e8e2d4', '4c9a6a', 'e0a63a', 'c85d8a', '5c6b7f', 'f2efe8', '3b9d8f']): box((0, 0, .06+i*.1), (.95-.02*(i % 3), .8, .1), M(c, .9), .045, parent=G.pl, seg=3)
        box((0, 0, .45), (.95, .8, .05), M('b9c3cd', .25, .8), .01, parent=G.mt)
        for x in (-1.05, 1.05): box((x, 0, .84), (1.3, 1.1, .06), '33486f', .02); box((x, 0, .4), (.16, .16, .82), '33486f', .02)
        G.shd = []
        for x in (-1.05, 1.05): noshadow(box((x, 1.6, 2.5), (1.5, .06, 1.2), M('e8ecf1', .9, emi=.35), .02)); G.shd.append(noshadow(box((x, 1.56, 2.5), (.95, .02, .7), M('6f7884', .9), .02)))
        cyl((-1.05, 1.62, 1.0), .04, 2, '33486f'); cyl((1.05, 1.62, 1.0), .04, 2, '33486f')
BUILD['pair'] = b_pair
def b_dual():
    with world('dual'):
        navy('d'); G.db = {}
        for n, c, me in [('light', 'e0893a', 0), ('heavy', 'b9c3cd', .8)]:
            e = empty((0, 0, 1.3)); box((0, 0, 0), (.42, 1.5, 1.7), M(c, .4 if me else .8, me), .06, parent=e); box((0, 0, -1.05), (.12, .3, .5), '33486f', .01, parent=e); box((0, 0, -1.27), (.6, .9, .05), '33486f', .01, parent=e); G.db[n] = e
        G.hi = [mkwave('ff6a2a', .02, 230) for _ in range(3)]; G.lo = [mkwave('5ad1ff', .02, 230) for _ in range(3)]
        box((-3.0, 0, 1.3), (.6, .9, 1.7), M('58626e', .35, .5), .05); box((-3.0, 0, .3), (.3, .4, .5), '33486f', .02)
BUILD['dual'] = b_dual
def dual(t, which, hi_thru, lo_thru, k=1.):
    use('dual'); nl()
    for n, e in G.db.items(): hide(e, n != which)
    for i, w in enumerate(G.hi+G.lo):
        h = i < 3; y = -.45+.45*(i % 3); z = 1.82-.2*(i % 3) if h else 1.02-.2*(i % 3); th = hi_thru if h else lo_thru; end = 2.7 if (which is None or (i % 3) < th) else -.2; end = min(end, lerp(-2.6, 2.7, k)); hide(w, end <= -2.58); wave(w, -2.65, end, y, z, .16 if h else .42, .055 if h else .085, t*(9 if h else 6))
# ---- things on a table that all look orange
def jar(p, c, lid, par=None): e = empty(p, par); lathe([(0, 0), (.1, 0), (.11, .02), (.11, .2), (.085, .24), (0, .24)], M(c, .25), parent=e); cyl((0, 0, .265), .092, .06, M(lid, .4), parent=e, bev=.008); box((0, -.1, .11), (.13, .03, .1), 'f4f1e8', .012, parent=e); return e
def b_tab():
    with world('tab'):
        navy('tb'); box((0, 0, .7), (3.4, 1.3, .07), 'd8dde2', .02); [box((q*1.5, r*.5, .34), (.08, .08, .68), M(ST, .35, .6), .01) for q in (-1, 1) for r in (-1, 1)]
        def grp(n, x, mk): e = empty((x, 0, .737)); mk(e); G.tb[n] = e
        G.tb = {}; G.tbo = {}
        def blk(e): box((0, 0, .09), (.34, .2, .18), M('e9e0c8', .85), .02, parent=e); box((0, 0, .09), (.1, .206, .186), M('8b8f96', .6), .02, parent=e)
        def chz(e): poly([(-.2, -.15, 0), (.24, 0, 0), (-.2, .15, 0)], M('f3c03d', .5), e, .19); [ball(p, .026, 'd99f22', e, (1, 1, .25)) for p in [(-.1, -.05, .19), (.05, .01, .19), (-.12, .07, .19)]]; [ball(p, .024, 'd99f22', e, (1, .3, 1)) for p in [(-.1, -.112, .1), (.06, -.058, .07)]]
        def pnb(e): jar((0, 0, 0), 'b9772f', 'c9402f', e)
        def cho(e):
            for i in range(5):
                for j in range(3): box((-.2+i*.1, -.1+j*.1, .055), (.092, .092, .05), M('5a321c', .35), .014, parent=e)
            box((0, 0, .025), (.5, .3, .04), M('5a321c', .35), .01, parent=e)
        for n, x, f in [('blk', -1.2, blk), ('chz', -.4, chz), ('pnb', .4, pnb), ('cho', 1.2, cho)]: grp(n, x, f)
        for n, e in G.tb.items(): G.tbo[n] = [(o, o.material_slots[0].material) for o in e.children_recursive if o.type == 'MESH']
        G.clo = [box((-.5+.0*i, 0, .765+.05*i), (.5, .4, .05), M(c, .9), .02) for i, c in enumerate(['3f7fbf', 'e8e2d4', '4c9a6a'])]
        G.can = [cyl((.35+.22*i, 0, .85), .066, .22, M('c3cad1', .25, .8), bev=.008) for i in range(3)]; G.fst = []
        for i in range(3): e = empty((-.5+i*.5, 0, .85)); cyl((0, 0, 0), .13, .06, M('b9c3cd', .25, .9), parent=e, n=6); cyl((0, 0, .14), .07, .25, M('b9c3cd', .25, .9), parent=e); G.fst.append(e)
BUILD['tab'] = b_tab
def tab(t, show, orange=0.):
    use('tab'); nl()
    for n, e in G.tb.items():
        hide(e, n not in show)
        for o, m in G.tbo[n]: paint(o, M('ffae3d', .6) if orange > .5 else m)
    for o in G.clo: hide(o, 'clo' not in show)
    for o in G.can: hide(o, 'can' not in show)
    for o in G.fst: hide(o, 'fst' not in show)
# ---- inspection table in the hall, swab and trace machine
def b_insp():
    with world('insp'):
        hall_shell(); box((0, 0, .86), (2.6, .95, .06), M('c9d0d7', .3, .5), .02); [box((q*1.15, r*.36, .42), (.07, .07, .84), M(ST, .35, .6), .01) for q in (-1, 1) for r in (-1, 1)]
        G.ib = Bag(); G.ib.at((-.35, 0, 1.0)); G.io = Person(1, (-.3, .78, 0), -math.pi/2, officer=True); G.ip = Person(2, (-.6, -1.35, 0), math.pi/2)
        G.sw = box((0, 0, 0), (.075, .05, .006), 'fbfbf8', .002); G.td = empty((.75, .05, .89)); box((0, .05, .17), (.42, .4, .34), WH, .05, parent=G.td, seg=4); box((0, -.156, .24), (.3, .01, .14), M('123a5c', .2, emi=.3), .01, parent=G.td); box((0, -.17, .07), (.16, .04, .03), DK, .005, parent=G.td); G.tl = ball((.16, -.155, .12), .014, M('35d07f', .5, emi=2), G.td)
        text('CLEAR', (0, -.163, .24), .06, M('8dffb8', .5, emi=2), parent=G.td); s = Scanner(); s.root.location = (-4.2, 4.6, 0); s.bagx(9); G.pt = [ball((0, 0, 0), .0035, M('ffcf4a', .5, emi=2), n=8) for _ in range(26)]
BUILD['insp'] = b_insp
def b_desk():
    with world('desk'):
        hall_shell(); box((0, 0, .76), (1.9, .8, .05), 'e4e7ea', .015); [box((q*.88, 0, .37), (.05, .7, .74), 'c4cad0', .01) for q in (-1, 1)]; G.ds = Person(3, (0, -.72, 0), math.pi/2, officer=True); cyl((0, -.76, .42), .24, .07, DK, bev=.02); cyl((0, -.76, .2), .03, .4, DK); cyl((0, -.76, .02), .26, .04, DK)
        monitor((-.36, .12, 1.12), 'x_top.jpg', w=.66, h=.371); monitor((.36, .12, 1.12), 'x_side.jpg', w=.66, h=.371); box((0, -.22, .795), (.46, .16, .02), DK, .006); s = Scanner(accent='1ea0a8'); s.root.location = (.6, 3.2, 0); s.bagx(9)
        G.rb = [noshadow(box(p, z, M('ff2b1f', .5, emi=1), 0)) for p, z in [((-.266, .098, 1.288), (.156, .004, .006)), ((-.266, .098, 1.168), (.156, .004, .006)), ((-.341, .098, 1.228), (.006, .004, .126)), ((-.191, .098, 1.228), (.006, .004, .126))]]
BUILD['desk'] = b_desk
