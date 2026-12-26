from kit import *
WH = 'e9edf1'; NV = '22365a'; GR = '9aa5b1'; DK = '23272e'; OR = 'ff5a1f'; ST = 'b9c0c8'
def bright(): light()
def dim(k=1.): light(d=(-.55, -.6, .75), e=lerp(4.2, .9, k), amb=lerp(.62, .2, k), exp=0)
# ---------------------------------------------------------------- conveyor
class Belt:
    """belt from x0 to x1 at height z; roll(s) moves the belt marks by s metres"""
    def __init__(s, x0, x1, z=.72, w=.62, parent=None, legs=True):
        s.x0, s.x1 = x0, x1; L = x1-x0; c = (x0+x1)/2; s.root = empty((0, 0, 0), parent)
        box((c, 0, z-.035), (L, w, .05), '2b2f36', .02, parent=s.root)
        for q in (-1, 1): box((c, q*(w/2+.035), z-.05), (L+.04, .06, .15), M(ST, .35, .6), .015, parent=s.root)
        for x in (x0, x1): cyl((x, 0, z-.045), .045, w, M(GR, .3, .7), (math.pi/2, 0, 0), s.root)
        s.n = int(L/.25); s.m = [box((0, 0, z-.0085), (.012, w-.02, .004), '4a515c', 0, parent=s.root) for _ in range(s.n)]
        if legs:
            for x in (x0+.15, x1-.15):
                for q in (-1, 1): box((x, q*(w/2+.03), (z-.1)/2), (.06, .06, z-.1), M(ST, .35, .6), .01, parent=s.root)
        s.roll(0)
    def roll(s, d):
        L = s.x1-s.x0
        for i, m in enumerate(s.m): m.location.x = s.x0+(i*L/s.n+d) % L
# ---------------------------------------------------------------- the bag and what is in it (bag centre at origin, lying flat, x long)
XO, XG, XB = 'fab766', '74c988', '3d78d8'
def items(xr=False, parent=None):
    """every object in the bag. xr: x-ray picture colours. returns dict name -> empty"""
    D = {}; m = (lambda c, x, r=.5, me=0., d=.42: XR(x, d) if xr else M(c, r, me))
    def g(n, p, rz=0): e = empty(p, parent); e.rotation_euler.z = rz; D[n] = e; return e
    e = g('laptop', (-.03, .035, .062)); box((0, 0, 0), (.33, .225, .018), m('8f98a3', XG, .3, .7, .35), .008, parent=e); box((0, 0, .0), (.2, .07, .008), m('333842', XO, d=.5), .003, parent=e)
    if xr:
        box((-.06, .06, 0), (.13, .06, .01), XR(XB, .4), .002, parent=e)
        for i in range(4): cyl((.03+.03*i, .07, 0), .011, .01, XR(XB, .45), parent=e)
    else: box((0, 0, .0095), (.06, .04, .001), 'dfe5ea', 0, parent=e)
    e = g('shoes', (.17, -.07, -.055), .1)
    for q in (0, 1):
        s = empty((0, q*.105-.03, 0), e); box((0, 0, -.018), (.27, .082, .024), m('f2f2f0', XO, d=.35), .011, parent=s, seg=3); ball((.075, 0, .012), .043, m('d8472f', XO, d=.25), s, (1.35, .92, .75)); ball((-.06, 0, .022), .046, m('d8472f', XO, d=.25), s, (1.45, .82, 1.0)); box((.0, 0, .005), (.15, .066, .045), m('d8472f', XO, d=.2), .02, parent=s, seg=3)
    e = g('clothes', (-.14, .075, -.045))
    for i, c in enumerate(['3f7fbf', 'e8e2d4', '4c9a6a', 'e0a63a']): box((0, 0, -.042+i*.027), (.2-.006*i, .15, .025), m(c, XO, .9, d=.16), .012, parent=e, seg=3)
    e = g('bottle', (-.135, -.112, -.02)); r = (0, math.pi/2, 0)
    lathe([(0, -.1), (.032, -.1), (.034, -.09), (.034, .045), (.014, .075), (.014, .09), (0, .09)], XR(XO, .38) if xr else M('58a9d8', .15, a=1), rot=r, parent=e); cyl((.1, 0, 0), .017, .022, m('f4f4f4', XO), r, e)
    e = g('cheese', (.135, .115, -.05), -.12); poly([(-.055, -.045, -.03), (.065, 0, -.03), (-.055, .045, -.03)], XR(XO, .75) if xr else M('f3c03d', .5), e, .06)
    if not xr:
        for p in [(-.03, -.02, .0305), (.012, .004, .0305), (-.034, .022, .0305)]: ball(p, .008, 'd99f22', e, (1, 1, .2))
    e = g('keys', (.215, .128, .05)); tube([(.017*math.cos(a*.4), .017*math.sin(a*.4), 0) for a in range(16)], .0022, m('c9ced4', XB, .25, .9, .8), e, True)
    for a in (.2, 1.0, -.7):
        k = empty((0, 0, 0), e); k.rotation_euler.z = a; cyl((-.034, 0, 0), .0125, .0035, m('c9ced4', XB, .25, .9, .7), parent=k); box((-.07, 0, 0), (.05, .008, .003), m('c9ced4', XB, .25, .9, .75), 0, parent=k); box((-.085, .006, 0), (.014, .006, .003), m('c9ced4', XB, .25, .9, .75), 0, parent=k)
    e = g('book', (.17, .02, .02), .05); box((0, 0, 0), (.15, .1, .024), m('8d3b52', XO, .7, d=.4), .004, parent=e); box((.003, 0, 0), (.15, .094, .019), m('f3efe2', XO, .9, d=.1), 0, parent=e)
    e = g('phone', (.03, -.125, .06), .15); box((0, 0, 0), (.148, .07, .009), m('16181d', XG, .2, .2, .45), .006, parent=e)
    if xr: box((.02, 0, 0), (.07, .04, .004), XR(XB, .4), .002, parent=e)
    else: box((0, 0, .005), (.138, .062, .0006), M('2c5f94', .1), 0, parent=e)
    e = g('cable', (-.02, -.055, .055)); tube([((.018+.004*math.sin(a*.9))*math.cos(a*.5)*1.5, (.018+.004*math.cos(a*.7))*math.sin(a*.5), a*.0004) for a in range(40)], .0022, m('f1f1f1', XG, .5, 0, .6), e); box((.045, .01, 0), (.03, .028, .022), m('f1f1f1', XG, d=.5), .004, parent=e)
    if xr:
        f = g('frame', (0, 0, 0))
        for q in (-1, 1): box((0, q*.045, -.098), (.5, .008, .004), XR(XB, .6), 0, parent=f); cyl((-.262, q*.13, -.09), .022, .02, XR(XB, .5), (math.pi/2, 0, 0), f)
    return D
class Bag:
    """hard cabin case .55 x .37 x .22 lying flat; shell colour, optional contents"""
    def __init__(s, parent=None, col='c9402f', full=False, ghostly=False):
        s.root = empty((0, 0, 0), parent); s.c = col; mt = M(col, .35) if not ghostly else M('bcd7ee', .2, a=.16)
        def shell(z0, h, par, sg):
            o = box((0, 0, z0), (.55, .37, h), mt, .045, parent=par, seg=4); s.sh.append(o)
            if not ghostly:
                for i in range(5): s.rb.append(box((0, -.12+i*.06, z0+sg*(h/2)), (.44, .02, .008), mt, .004, parent=par))
            return o
        s.sh = []; s.rb = []; s.base = empty((0, 0, 0), s.root)
        if full:      # open case: a tray with walls, contents visible, lid hinged at the back
            for p, z in [((0, 0, -.106), (.55, .37, .008)), ((-.271, 0, -.055), (.008, .37, .11)), ((.271, 0, -.055), (.008, .37, .11)), ((0, -.181, -.055), (.55, .008, .11)), ((0, .181, -.055), (.55, .008, .11))]: s.sh.append(box(p, z, mt, .004, parent=s.base))
            s.lid = empty((0, .185, 0), s.root)
            for p, z in [((0, -.185, .106), (.55, .37, .008)), ((-.271, -.185, .055), (.008, .37, .11)), ((.271, -.185, .055), (.008, .37, .11)), ((0, -.366, .055), (.55, .008, .11)), ((0, -.004, .055), (.55, .008, .11))]: s.sh.append(box(p, z, mt, .004, parent=s.lid))
            for i in range(5): box((0, -.305+i*.06, .112), (.44, .02, .006), mt, .003, parent=s.lid)
            box((0, -.185, .0995), (.53, .35, .003), M('6a6660', .9), 0, parent=s.lid); s.it = items(False, s.root)
        else:
            shell(0, .22, s.base, 1)
            if not ghostly: box((0, 0, 0), (.556, .376, .012), DK, .003, parent=s.base)
        for q in (-1, 1): cyl((-.272, q*.13, -.09), .024, .022, DK, (math.pi/2, 0, 0), s.base)
        tube([(.27, -.07, 0), (.302, -.07, 0), (.308, -.06, 0), (.308, .06, 0), (.302, .07, 0), (.27, .07, 0)], .009, DK, s.base)
    def at(s, p, rz=0): s.root.location = p; s.root.rotation_euler.z = rz; return s
    def open(s, k): s.lid.rotation_euler.x = -1.95*k; return s
def tray(p, parent=None): 
    e = empty(p, parent); box((0, 0, .01), (.56, .42, .015), '7c8794', .006, parent=e)
    for q in (-1, 1): box((0, q*.205, .05), (.56, .015, .085), '7c8794', .006, parent=e); box((q*.275, 0, .05), (.015, .42, .085), '7c8794', .006, parent=e)
    return e
# ---------------------------------------------------------------- the classic scanner. centre at origin, belt along x, front = -y
CURL = {}
def strip(p, r, L):
    """one lead-rubber strip: five jointed pieces, so it can drape over a bag"""
    e = empty(p, r); par = e; CURL[e.name] = []; n = 6
    for i in range(n): j = empty((0, 0, -L/n if i else 0), par); box((0, 0, -L/n/2), (.009, .0735, L/n+.006), M('202327', .6), 0, parent=j); CURL[e.name].append(j); par = j
    return e
def curl(e, k):
    pv = 0
    for j, A in zip(CURL[e.name], (14, 28, 46, 66, 82, 88)): a = -math.radians(A)*k; j.rotation_euler.y = a-pv; pv = a
class Scanner:
    def __init__(s, parent=None, accent='2c6fb5'):
        s.root = empty((0, 0, 0), parent); r = s.root; pw = M(WH, .35); s.front = empty((0, 0, 0), r); s.top = empty((0, 0, 0), r); s.back = empty((0, 0, 0), r); s.guts = empty((0, 0, 0), r)
        box((0, 0, .28), (1.24, 1.0, .5), pw, .03, parent=r)                                  # plinth
        for x in (-.5, .5):
            for q in (-1, 1): cyl((x, q*.4, .025), .04, .06, DK, parent=r)
        box((0, .475, .98), (1.24, .05, .92), pw, .02, parent=s.back)
        box((0, -.475, .98), (1.24, .05, .92), pw, .02, parent=s.front); box((0, -.503, 1.2), (1.24, .008, .13), M(accent, .4), 0, parent=s.front); box((0, -.503, .4), (1.24, .008, .03), M(accent, .4), 0, parent=r)
        box((0, 0, 1.45), (1.24, 1.0, .05), pw, .02, parent=s.top); cyl((.45, -.3, 1.482), .05, .02, DK, parent=s.top, bev=.004); lathe([(.038, 0), (.038, .045), (.034, .062), (.02, .074), (0, .077)], M('e8830c', .12, spec=.8), (.45, -.3, 1.492), parent=s.top, n=32); [lathe([(.0386, z_), (.0398, z_+.002), (.0386, z_+.004)], M('b9620a', .2), (.45, -.3, 1.492), parent=s.top, n=32) for z_ in (.01, .022, .034)]
        for x in (-.6, .6):                                                                   # end frames with the tunnel mouth
            box((x, 0, 1.31), (.04, .95, .26), pw, .01, parent=r)
            for q in (-1, 1): box((x, q*.405, .95), (.04, .14, .48), pw, .01, parent=r)
        s.hoods = empty((0, 0, 0), r); s.hf = empty((0, 0, 0), s.hoods); s.ht = empty((0, 0, 0), s.hoods)
        for q in (-1, 1):
            box((q*.88, 0, 1.2), (.54, .78, .04), pw, .015, parent=s.ht); box((q*.88, .37, .95), (.54, .04, .5), pw, .015, parent=s.hoods); box((q*.88, -.37, .95), (.54, .04, .5), pw, .015, parent=s.hf)
        s.cur = []
        for x in (-1.13, -.64, .64, 1.13):
            for i in range(9): s.cur.append((x, strip((x, -.3+i*.075, 1.18), r, .45)))
            box((0, -.0, .008), (.02, .69, .022), M('6b7278', .4, .8), .002, parent=s.cur[-5][1])
        s.belt = Belt(-2.7, 2.7, .72, .6, r)
        # inside: x-ray source low at the front, L of detectors along the back and the top
        g = s.guts; s.src = empty((0, -.33, .56), g); s.srcb = box((0, 0, -.02), (.3, .17, .17), M('58626e', .35, .5), .02, parent=s.src); s.slit = box((0, .02, .065), (.016, .1, .003), M(OR, .4, emi=.5), 0, parent=s.src)
        s.det = [box((0, .375, .74+i*.04), (.05, .03, .034), M('2a8f74', .4), .003, parent=g) for i in range(15)]+[box((0, .36-i*.04, 1.34), (.05, .034, .03), M('2a8f74', .4), .003, parent=g) for i in range(18)]
        box((0, .405, 1.03), (.09, .03, .64), M('3a4452', .4, .5), .005, parent=g); box((0, .02, 1.372), (.09, .8, .03), M('3a4452', .4, .5), .005, parent=g)
        s.fan = None; s.S = Vector((0, -.29, .62)); s.beam(0)
    def cut(s, front=True, top=True):
        """open the machine: hide front and/or top covers"""
        hide(s.front, front); hide(s.hf, front); hide(s.top, top); hide(s.ht, top)
    def bagx(s, x):
        """curtains swing where the bag passes"""
        h, L, hb = .22, .45, .275; top = math.acos(h/L); tip = L*math.sin(top)              # strip hangs L below its hinge, bag top is h below it
        for cx, e in s.cur:
            p = x+hb-cx; q = x-hb-cx; a = 0 if p < 0 else min(math.atan(p/h), top) if q < tip else top*max(0, 1-(q-tip)/.06)
            curl(e, a/top*(1 if abs(e.location.y) < .23 else .1))
    def beam(s, on=.3, n=None):
        """fan sheet from the slit to the detector L"""
        if not s.fan:
            P = [(0, .355, .74), (0, .355, 1.32), (0, -.33, 1.32)]; s.fan = noshadow(poly([tuple(s.S)]+P, M('ff7a2f', .5, emi=2.2, a=.33), s.guts)); s.fan2 = [noshadow(tube([tuple(s.S), q], .0035, M('ff8a3c', .5, emi=3), s.guts)) for q in [(0, .355, .76+.08*i) for i in range(8)]+[(0, .3-.08*i, 1.32) for i in range(9)]]
        hide(s.fan, on <= 0)
        for f in s.fan2: hide(f, on <= 0)
    def lit(s, f):
        for i, d in enumerate(s.det): paint(d, M(OR, .4, emi=1.4) if f(i/32) else M('2a8f74', .4))
# ---------------------------------------------------------------- CT scanner: round gantry
CTD = lambda *a: None
class CT:
    def __init__(s, parent=None):
        s.root = empty((0, 0, 0), parent); r = s.root; pw = M('f1f3f5', .3); s.front = empty((0, 0, 0), r); s.back = empty((0, 0, 0), r)
        box((0, 0, .24), (2.1, 1.3, .44), pw, .04, parent=r)
        for q, e in ((-1, s.front), (1, s.back)):
            box((0, q*.655, .98), (2.1, .06, 1.1), pw, .03, parent=e)
        box((0, 0, 1.62), (2.1, 1.37, .2), pw, .08, parent=s.front, seg=4); box((0, -.69, 1.25), (2.1, .01, .1), M('1ea0a8', .4), 0, parent=s.front)
        CTD(r, s.front); s.ends = empty((0, 0, 0), r)
        for x in (-1.06, 1.06):
            box((x, 0, 1.4), (.05, 1.3, .42), pw, .02, parent=s.ends)
            for q in (-1, 1): box((x, q*.49, .92), (.05, .32, .6), pw, .02, parent=s.ends)
        s.belt = Belt(-3.2, 3.2, .72, .6, r); s.ring = empty((0, 0, .98), r); rg = s.ring; ax = (0, math.pi/2, 0); rim = empty((0, 0, .98), r)       # the round drum stays still: only what sits in it is seen turning, so its shine does not shimmer
        lathe([(.565, -.16), (.6, -.16), (.6, .16), (.565, .16), (.565, -.16)], M('c5ccd4', .3, .6), rot=ax, parent=rim, n=64)
        lathe([(.44, .13), (.59, .13), (.59, .155), (.44, .155), (.44, .13)], M('5a6676', .35, .5), rot=ax, parent=rim, n=64)
        s.tube = box((0, 0, .47), (.26, .22, .16), M(OR, .4), .02, parent=rg); box((0, .0, .385), (.05, .06, .03), DK, .005, parent=rg)
        s.det = [box((0, .43*math.sin(a), -.43*math.cos(a)), (.24, .036, .05), M('1f9f7f', .4), .004, (a, 0, 0), rg) for a in [(-24+i)*.0375*1.12 for i in range(49)]]
        s.fan = noshadow(poly([(0, 0, .37)]+[(0, .4*math.sin(a), -.4*math.cos(a)) for a in [(-12+i)*.075*1.1 for i in range(25)]], M('ff7a2f', .5, emi=2., a=.3), rg))
        for y in (-.5, .5): box((0, y, .55), (.2, .1, .3), M('77828f', .4, .5), .01, parent=r)
        s.cur = []
        for x in (-1.0, 1.0):
            for i in range(9): s.cur.append((x, strip((x, -.3+i*.075, 1.2), r, .46)))
            box((0, -.0, .008), (.02, .69, .022), M('6b7278', .4, .8), .002, parent=s.cur[-5][1])
    def cut(s, on=True): hide(s.front, on)
    def spin(s, a): s.ring.rotation_euler.x = a
    bagx = Scanner.bagx
# ---------------------------------------------------------------- monitor desk
def monitor(p, img, parent=None, yaw=0, w=.62, h=.35, stand=True):
    e = empty(p, parent); e.rotation_euler.z = yaw; box((0, .016, 0), (w+.03, .03, h+.03), '15181d', .008, parent=e)
    q = noshadow(ob(mesh(('scr', w, h), lambda bm: _scr(bm, w, h)), IMG(img, 1.) if isinstance(img, str) else img, (0, -.0005, 0), parent=e)); e['s'] = 1
    if stand: box((0, .05, -h/2-.07), (.05, .03, .16), DK, .005, parent=e); box((0, .05, -h/2-.15), (.24, .16, .012), DK, .005, parent=e)
    return e, q
def _scr(bm, w, h):
    v = [bm.verts.new(p) for p in [(-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2)]]; f = bm.faces.new(v); u = bm.loops.layers.uv.new()
    for l, c in zip(f.loops, [(0, 0), (1, 0), (1, 1), (0, 1)]): l[u].uv = c
# ---------------------------------------------------------------- airport hall. scanners' belt along x; windows at +y
GLOSSP = lambda: M('0c1016', .08)
def plane(p, s=1., parent=None, livery='2c6fb5', body='f4f6f8', nose=True):
    """airliner about 38 m long at s=1, nose to +x"""
    e = empty(p, parent); e.scale = (s, s, s); b = M(body, .3); ax = (0, math.pi/2, 0); lv = M(livery, .35)
    lathe([(0, 19), (.75, 18.5), (1.35, 17.3), (1.8, 15.5), (2, 13), (2, -8), (1.75, -12), (1.1, -16.2), (.35, -19), (0, -19.1)], b, rot=ax, parent=e, n=28)
    for q in (-1, 1):
        o = poly([(4, q*1.6, -.7), (-2.5, q*1.6, -.7), (-6.2, q*17, .7), (-4.3, q*17, .7)], b, e, .28); o = poly([(-14.5, q*.6, .8), (-17.4, q*.6, .8), (-19, q*6.3, 1.2), (-17.6, q*6.3, 1.2)], b, e, .16)
        lathe([(.75, -1.7), (1.0, -1.2), (1.05, 1.2), (.95, 1.6), (.8, 1.5), (.75, -1.7)], lv, (1.6, q*5.6, -1.75), ax, e, 24); cyl((2.6, q*5.6, -1.75), .8, .1, DK, ax, e); box((.6, q*5.6, -.75), (2.2, .2, 1), b, .05, parent=e)
        for i in range(34): box((12.4-i*.68, q*1.93, .5), (.26, .12, .38), '1c2733', .05, parent=e)
        [box((x_, q*y_, z_), (.62, .05, .46), GLOSSP(), .04, (0, .42, q*a_), e) for x_, y_, z_, a_ in ((16.75, .62, 1.02, -1.05), (16.2, 1.16, .98, -.62), (15.5, 1.5, .98, -.3))]; box((-1.2, q*1.0, -1.25), (9.5, 2.2, 1.2), b, .5, parent=e, seg=4); poly([(-5.8, q*16.9, .72), (-4.6, q*16.9, .72), (-5.7, q*17.6, 2.6), (-6.5, q*17.6, 2.6)], lv, e, .1)
    poly([(-12.8, -.13, 1.6), (-17.6, -.13, 1.2), (-20.2, -.13, 8), (-17.8, -.13, 8)], lv, e, .26); return e
def hall_shell():
    fl = TILE('c4c8cb', '9ba2a8', 1.2, .28); ob(mesh('flr', lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=30)), fl)
    H = 6.2; Y = 9.
    noshadow(box((0, Y, .35), (60, .3, .7), 'e8e4da', .02)); noshadow(box((0, Y, H-.35), (60, .3, .9), 'f3f1ea', .02))
    for i in range(-10, 11): noshadow(box((i*3, Y, H/2), (.18, .34, H), 'dfe3e6', .03))
    noshadow(box((0, Y+.02, 3.6), (60, .1, .1), 'dfe3e6', .02)); noshadow(box((0, 0, H), (60, 30, .1), 'f5f3ee', 0))
    for i in range(-7, 8): noshadow(box((i*3.4, 0, H-.07), (.35, 22, .06), M('fff8ea', .5, emi=2.2), .02))
    for x in (-26, 26): noshadow(box((x, 0, H/2), (.3, 30, H), 'dcd8cf', 0))
    noshadow(box((0, -17, H/2), (60, .3, H), 'dcd8cf', 0))
    for i in range(-3, 4): noshadow(cyl((i*8+4, 6.6, H/2), .32, H, 'eceae4'))
    ob(mesh('apr', lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=400)), M('8d949a', .9), (0, 412, -3.5)); noshadow(plane((2, 48, .4), 1., livery='c9402f')).rotation_euler.z = math.pi
    q = plane((-42, 70, .4), 1., livery='2c6fb5'); q.rotation_euler.z = math.pi
    for i in range(9): ball((-180+i*45, 330, -12), 30, 'a9bdc4', s=(1.9, .5, .8+.25*(i % 3)))
def rope(x0, y0, x1, y1, parent=None):
    for x, y in ((x0, y0), (x1, y1)): cyl((x, y, .48), .025, .96, M(GR, .3, .8), parent=parent); cyl((x, y, .015), .16, .03, M(GR, .3, .8), parent=parent)
    tube([(lerp(x0, x1, k/8), lerp(y0, y1, k/8), .88-.1*math.sin(math.pi*k/8)) for k in range(9)], .018, '2c6fb5', parent)
