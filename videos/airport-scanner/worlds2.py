from worlds import *
def b_ct3():
    with world('ct3'):
        W_ = M('eef2f6', 1, emi=.93); e = empty((0, 0, 0)); noshadow(ob(mesh('sph', lambda bm: bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=16, radius=6)), W_, (0, 0, 0)))
        G.m3 = empty((0, 0, 0)); G.mi = items(True, G.m3); G.mh = {n: v.location.copy() for n, v in G.mi.items()}; G.msh = box((0, 0, 0), (.56, .38, .23), XR('f7d3a4', .1), .045, parent=G.m3, seg=4); m = M('ff3b2f', .5, emi=.95)
        def cage(L, n, par):
            r = empty((0, 0, 0), par)
            for a in range(3):
                for i in (-1, 1):
                    for j in (-1, 1):
                        z = [.0025]*3; z[a] = L[a]; p = [0, 0, 0]; o = [k for k in range(3) if k != a]; p[o[0]] = i*L[o[0]]/2; p[o[1]] = j*L[o[1]]/2; noshadow(box(tuple(p), tuple(z), m, 0, parent=r))
            return r
        G.cgC = cage((.15, .12, .09), 'c', G.mi['cheese']); G.cgB = cage((.22, .085, .085), 'b', G.mi['bottle'])
BUILD['ct3'] = b_ct3
def ct3(t, rz, tilt=0, shell=1, lift=0, solo=None):
    use('ct3'); light(e=1.5, amb=.9); G.m3.rotation_euler = (tilt, 0, rz); hide(G.msh, not shell); hide(G.cgC, True); hide(G.cgB, True)
    for i, (n, v) in enumerate(G.mi.items()):
        v.location = G.mh[n]+Vector((0, 0, 0)); hide(v, solo is not None and n not in solo)
        if lift and n in ('laptop', 'phone', 'book', 'keys', 'cable'): v.location.z += lift*(.13+.012*i)
    hide(G.cgC, True); hide(G.cgB, True)
# old lane next to a new lane
def b_lane():
    with world('lane'):
        hall_shell(); G.l1 = Scanner(); G.l2 = CT(); G.l2.root.location = (0, 3.9, 0); G.l1.bagx(9); G.l2.bagx(9); G.lt = tray((-1.75, 0, .72)); lp = empty((-1.75, 0, .785)); box((0, 0, 0), (.36, .25, .022), M('262a31', .35), .008, parent=lp); box((0, 0, .011), (.07, .045, .002), 'dfe5ea', 0, parent=lp)
        Bag().at((-2.4, 0, .835)); G.nb = Bag(col='3b9d8f').at((-1.9, 3.9, .835)); G.p1 = Person(2, (-1.9, -.85, 0), math.pi/2); G.p2 = Person(0, (-2.0, 3.0, 0), math.pi/2); Person(4, (.6, .95, 0), -math.pi/2, officer=True)
BUILD['lane'] = b_lane
def b_row():
    with world('row'):
        hall_shell(); G.ro = []; G.rn = []
        for i in range(3): s = Scanner(); s.root.location = (0, i*2.9-1, 0); s.bagx(9); G.ro.append(s); c = CT(); c.root.location = (0, i*2.9-1, 0); c.bagx(9); G.rn.append(c)
        G.cmpb = Bag(col='4a4f59'); hide(G.cmpb.root, True)
BUILD['row'] = b_row
# map of the United States, pins are only a picture of "many airports"
US = [(-124.7, 48.4), (-123, 49), (-95.2, 49), (-94.6, 48.7), (-89.5, 48), (-88.4, 48.3), (-84.8, 46.7), (-82.5, 45.3), (-82.4, 43), (-83.1, 42), (-79, 42.8), (-79, 43.3), (-76.3, 43.6), (-75, 45), (-71.5, 45), (-69.2, 47.4), (-67.8, 47), (-67, 44.8), (-70, 43.7), (-70, 41.7), (-74, 40.6), (-75.5, 38.5), (-76, 36.8), (-75.6, 35.2), (-78, 33.9), (-81, 32), (-81.4, 30.5), (-80, 27), (-80.4, 25.2), (-81.8, 26), (-82.8, 28), (-84, 30), (-86.5, 30.4), (-89.5, 30.2), (-89.3, 29.2), (-91.5, 29.5), (-94, 29.6), (-97, 28), (-97.2, 25.9), (-99.2, 26.5), (-101.4, 29.8), (-103.2, 29), (-104.7, 29.8), (-106.5, 31.8), (-108.2, 31.8), (-108.2, 31.3), (-111, 31.3), (-114.8, 32.5), (-117.1, 32.5), (-118.5, 34), (-120.6, 34.6), (-122.4, 37.2), (-124.3, 40.3), (-124.2, 43)]
def b_us():
    with world('us'):
        navy('us'); f = lambda q: ((q[0]+96)*.085, (q[1]-38)*.108+.0, .14); P = [f(q) for q in US]; poly(P, M('4d74a8', .6), None, .12); rnd = random.Random(7); G.pin = []
        def inside(x, y):
            c = False
            for (a, b), (d, e) in zip([p[:2] for p in P], [p[:2] for p in P[1:]+P[:1]]):
                if (b > y) != (e > y) and x < (d-a)*(y-b)/(e-b)+a: c = not c
            return c
        while len(G.pin) < 296:
            x, y = rnd.uniform(-2.4, 2.4), rnd.uniform(-1.4, 1.2)
            if x < 0 and rnd.random() < .45: continue
            if inside(x, y) and all(inside(x+a, y+b) for a, b in ((.05, 0), (-.05, 0), (0, .05), (0, -.05))): G.pin.append(noshadow(ball((x, y, .17), .026, M(OR, .4), n=10)))
BUILD['us'] = b_us
def b_body():
    with world('body'):
        hall_shell(); cyl((0, 0, .04), 1.05, .08, 'dfe4e8', bev=.02, n=48); G.cap = cyl((0, 0, 2.42), 1.05, .16, 'eef1f4', bev=.03, n=48); G.bp = []
        for q in (0, 1):
            e = empty((0, 0, 1.2)); G.bp.append(e); lathe([(.92, -1.1), (.98, -1.1), (.98, 1.1), (.92, 1.1), (.92, -1.1)], M('3d4b60', .35), parent=e, n=10, a0=-.42+q*math.pi, a1=.42+q*math.pi); x = 1-2*q
            box((x*.91, 0, 0), (.02, .1, 2.0), M(OR, .4), .005, parent=e)
        for a in (45, 135, 225, 315): cyl((1.0*math.cos(math.radians(a)), 1.0*math.sin(math.radians(a)), 1.22), .035, 2.3, M(ST, .3, .7))
        for q in (0, 1): lathe([(1.03, -1.1), (1.035, -1.1), (1.035, 1.1), (1.03, 1.1), (1.03, -1.1)], M('bfe0f2', .1, a=.16), (0, 0, 1.2), n=14, a0=math.radians(45+q*180), a1=math.radians(135+q*180))
        G.bper = Person(0, (0, 0, .08), 0); G.bper.pose('up'); G.bph = box((.086, -.112, .82), (.014, .075, .15), M('16181d', .2), .006); G.arc = [noshadow(tube([(0, 0, 0)]*17, .007, M('5ad1ff', .5, emi=2))) for _ in range(12)]
        # screen with the plain outline
        G.bs = empty((2.0, -1.0, 1.35)); G.bs.rotation_euler.z = math.radians(38); box((0, .03, 0), (.62, .05, .82), '15181d', .02, parent=G.bs); noshadow(box((0, 0, 0), (.56, .01, .76), M('eef3f7', .6, emi=.8), 0, parent=G.bs)); cyl((2.0, -.96, .45), .03, .95, M(ST, .3, .7)); cyl((2.0, -.96, .02), .2, .04, M(ST, .3, .7)); g = M('9aa7b6', .8, emi=.35)
        for x in (-.12, .12): e = empty((x, -.012, 0), G.bs); fig(e, g)
        G.bbx = noshadow(box((-.12+.04, -.018, -.04), (.07, .004, .07), M('ffc21f', .5, emi=.9), 0, parent=G.bs)); G.bof = Person(3, (2.75, -1.75, 0), math.radians(125), officer=True)
def fig(e, g):
    f = lambda p, z, r=.012: noshadow(box(p, z, g, r, parent=e)); noshadow(cyl((0, 0, .235), .038, .006, g, (math.pi/2, 0, 0), e)); f((0, 0, .1), (.1, .006, .18)); f((-.028, 0, -.13), (.04, .006, .28)); f((.028, 0, -.13), (.04, .006, .28))
    for q in (-1, 1): o = f((q*.075, 0, .15), (.026, .006, .1)); o.rotation_euler.y = q*.9; f((q*.1, 0, .23), (.024, .006, .13))
BUILD['body'] = b_body
def b_rad():
    with world('rad'):
        navy('r'); G.rph = empty((-1.7, 0, 1.0)); box((0, 0, 0), (.62, .07, 1.25), M('16181d', .25), .05, parent=G.rph, seg=4); box((0, -.036, 0), (.54, .004, 1.12), M('2c6fb5', .2, emi=.3), .02, parent=G.rph); box((-1.7, 0, .2), (.5, .4, .38), '33486f', .03)
        e = empty((1.7, .2, 0)); G.rcar = e; mt = M('d8472f', .25); e.rotation_euler.z = math.pi-.5
        poly([(-.95, -.38, .22), (.95, -.38, .22), (.98, -.38, .4), (.55, -.38, .5), (-.9, -.38, .52), (-.97, -.38, .36)], mt, e, 0); lm = lambda: None
        box((0, 0, .36), (1.95, .82, .3), mt, .1, parent=e, seg=4); box((-.12, 0, .6), (1.05, .7, .3), M('27303c', .15), .12, parent=e, seg=4); box((-.12, 0, .72), (.8, .66, .08), mt, .035, parent=e)
        for x in (-.6, .6):
            for q in (-1, 1): cyl((x, q*.36, .19), .19, .14, '17191d', (math.pi/2, 0, 0), e); cyl((x, q*.435, .19), .11, .01, M(ST, .3, .8), (math.pi/2, 0, 0), e)
        for q in (-1, 1): box((.97, q*.28, .4), (.03, .16, .07), M('fff3c4', .4, emi=.9), .01, parent=e)
        G.ra = [noshadow(tube([(0, 0, 0)]*17, .012, M('5ad1ff', .5, emi=2))) for _ in range(8)]
BUILD['rad'] = b_rad
def arc(o, c, r, a0, a1, z):
    for i, q in enumerate(o.data.splines[0].points): a = lerp(a0, a1, i/16); q.co = (c[0]+r*math.cos(a), c[1]+r*math.sin(a), z, 1)
def b_safe():
    with world('safe'):
        navy('sf'); box((0, 0, .7), (3.4, 1.3, .07), 'd8dde2', .02); [box((q*1.5, r*.5, .34), (.08, .08, .68), M(ST, .35, .6), .01) for q in (-1, 1) for r in (-1, 1)]
        G.sf = empty((0, 0, .737)); e = empty((-.55, 0, 0), G.sf); poly([(-.16, -.12, 0), (.2, 0, 0), (-.16, .12, 0)], M('f3c03d', .5), e, .15); ball((-.02, -.24, .06), .06, 'c9402f', e)
        e = empty((0, 0, 0), G.sf); cyl((0, 0, .1), .075, .2, M('e8852c', .25), parent=e, bev=.01); cyl((0, 0, .225), .082, .05, 'f6f6f4', parent=e, bev=.008); box((0, -.072, .1), (.1, .02, .1), 'fbfbf8', .008, parent=e); [ball((-.12+.05*i, -.18, .012), .02, ['f6f6f4', 'd9534f', 'f6f6f4'][i], e, (1.3, .8, .6)) for i in range(3)]
        e = empty((.55, 0, 0), G.sf); o = box((0, 0, .17), (.17, .018, .34), M('16181d', .2), .015, (-.18, 0, 0), e); box((0, -.0115, .17), (.155, .002, .315), M('2c5f94', .1, emi=.2), .008, (-.18, 0, 0), e); box((0, .06, .05), (.12, .12, .1), '7c8794', .01, parent=e)
        G.fl = empty((0, 0, .737)); cyl((-.3, 0, .16), .1, .3, M('f2b632', .35), parent=G.fl, bev=.01); [cyl((-.3, 0, z), .105, .02, M('23262b', .4), parent=G.fl) for z in (.005, .315)]; cyl((-.3, 0, .345), .035, .05, M('23262b', .4), parent=G.fl); G.fst2 = [box((-.12+.1*i+.05, -.05, .16), (.1, .004, .26), M('6b4a2c', .3), 0, parent=G.fl) for i in range(9)]
        for i in range(9):
            for z in (.045, .275):
                for j in (-1, 1): box((-.07+.1*i+j*.025, -.0525, z), (.022, .002, .016), 'e9edf2', 0, parent=G.fl)
        G.fpx = [box((-.07+.1*i, -.0525, .16), (.084, .002, .17), M('a87a4a', .4), 0, parent=G.fl) for i in range(9)]
BUILD['safe'] = b_safe
