from worlds2 import *
def nightl(k=1.): light(d=(-.4, -.5, .7), e=4.6*k, col='b7c6e0', amb=1.1*k, sky=('39465a', '1c2636', '0b111c'))
WG = lambda c, k=.95: M(c, .5, emi=k)
def b_rwy():
    with world('rwy'):
        ob(mesh('ng', lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=600)), M('23282a', .95)); box((0, 0, .02), (900, 46, .04), CONC('3c4044', '2e3236', .5), 0)
        for i in range(-24, 25):
            box((i*18, 0, .05), (8, .5, .02), M('c9d1da', .8), 0)
            for q in (-1, 1): noshadow(ball((i*18, q*22, .5), .22, M('ffe2b0', .5, emi=9), n=10))
        G.jet = plane((0, 0, 4), 1., livery='3c5a7a'); rnd = random.Random(2); nj_lights(G.jet)
        for i in range(60): x = -420+i*14; h = rnd.uniform(5, 16); box((x, 230, h/2), (11, 14, h), M('39404a', .8), 0); [noshadow(box((x-3+j*3, 222.9, h*.3+k_*2.6), (1.2, .1, 1.1), M('ffdfa6', .5, emi=1.6), 0)) for j in range(3) for k_ in range(int(h/4)) if rnd.random() < .6]
def nj_lights(e):
    for q in (-1, 1): 
        for i in range(34): noshadow(box((12.4-i*.68, q*2.0, .5), (.24, .04, .34), M('ffe9bf', .5, emi=2.2), .05, parent=e))
        noshadow(ball((-5.2, q*17, .75), .2, WG('ff4d42' if q > 0 else '48e08a'), e, n=8))
BUILD['rwy'] = b_rwy
def b_town():
    with world('town'):
        ob(mesh('tg', lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=900)), M('1d2620', .95)); rnd = random.Random(5)
        for i in range(170):
            a = rnd.uniform(0, 6.28); r = 150*rnd.random()**.6; x, y = r*math.cos(a)*1.5, r*math.sin(a); w, d, h = rnd.uniform(7, 11), rnd.uniform(6, 8), rnd.uniform(4, 6); e = empty((x, y, 0)); e.rotation_euler.z = rnd.choice([0, .3, 1.57, 1.87])
            rf_ = rnd.choice(['3b3330', '453a36', '34363b', '4a3f3a']); wl_ = rnd.choice(['8f8578', '7d7468', '9a958c', '6f6a66']); box((0, 0, h/2), (w, d, h), M(wl_, .85), .05, parent=e); box((w*.3, 0, h+2.9), (.9, .9, 1.9), M('5d4a40', .9), .03, parent=e); box((w*.02, -d/2-.04, 1.1), (1.0, .1, 2.2), M('3a2c24', .6), .02, parent=e); o = poly([(-w/2-.3, -d/2-.3, h), (w/2+.3, -d/2-.3, h), (w/2+.3, 0, h+3), (-w/2-.3, 0, h+3)], M(rf_, .85), e, .15); o = poly([(-w/2-.3, d/2+.3, h), (w/2+.3, d/2+.3, h), (w/2+.3, 0, h+3), (-w/2-.3, 0, h+3)], M(rf_, .85), e, .15)
            for q in (-1, 1):
                for j in range(2):
                    if rnd.random() < .7: noshadow(box((q*w*.27, (2*j-1)*(d/2+.03), h*.5), (1.3, .08, 1.2), M('ffd596', .5, emi=2.4), 0, parent=e)); box((q*w*.27, (2*j-1)*(d/2+.06), h*.5), (.09, .1, 1.25), M('d8d2c6', .6), 0, parent=e); box((q*w*.27, (2*j-1)*(d/2+.06), h*.5), (1.35, .1, .09), M('d8d2c6', .6), 0, parent=e)
        for i in range(46): t_ = i/46*6.28; r = 60+40*(i % 3); cyl((r*1.5*math.cos(t_), r*math.sin(t_), 3), .12, 6, '3b4552'); noshadow(ball((r*1.5*math.cos(t_), r*math.sin(t_), 6.2), .3, M('ffd9a0', .5, emi=9), n=10))
        for i in range(7): ball((-360+i*120, 340, -30), 90, M('26302a', .95), s=(1.2, .6, .9))
        for i in range(420): a = rnd.uniform(0, 6.28); u = rnd.uniform(-.03, .85); r = math.sqrt(1-u*u); noshadow(ball((900*r*math.cos(a), 900*r*math.sin(a), 1500+900*u), rnd.uniform(.9, 1.9), WG('dfe9ff', .8), n=6))
        G.tj = plane((0, 0, 260), 1.6, livery='3c5a7a'); nj_lights(G.tj)
BUILD['town'] = b_town
def b_hold():
    with world('hold'):
        box((0, 0, -.05), (9, 3.2, .1), M('7f8a96', .4, .5), 0); [box((x*.8, 0, .006), (.05, 3.2, .01), M('5b6672', .4, .6), 0) for x in range(-5, 6)]
        lathe([(1.76, -4.4), (1.76, 4.4)], M('6d7884', .5, .3), (0, 0, .35), (0, math.pi/2, 0), a0=math.pi/2, a1=math.pi*1.02); noshadow(box((0, 1.0, 1), (9, .05, 3), M('24272b', .8), 0)); G.hc = case((0, -.55, .24), col='4a2c18'); rnd = random.Random(9); C = ['2a2c30', '3a2a20', '4a3a2a', '2b3440', '3c3f36', '542a28', '23262b']
        for i in range(-4, 5):
            for j, (y, z) in enumerate([(-.55, .24), (.0, .24), (.0, .72), (.55, .24), (.55, .72), (.55, 1.2)]):
                if i == 0 and j == 0: continue
                case((i*.72+rnd.uniform(-.02, .02), y, z), col=rnd.choice(C), s=1.)
BUILD['hold'] = b_hold
def b_case():
    with world('case'):
        navy('cs'); box((0, 0, -.06), (3.2, 2, .1), pbr('wood_table_001', 1.6), .03); G.cx = e = empty((0, 0, .02)); mt = leather('6b4427'); li = M('a8967c', .95)
        for p, z in [((0, 0, .01), (.66, .48, .02)), ((-.325, 0, .06), (.02, .48, .12)), ((.325, 0, .06), (.02, .48, .12)), ((0, -.235, .06), (.66, .02, .12)), ((0, .235, .06), (.66, .02, .12))]: box(p, z, mt, .008, parent=e)
        G.clid = empty((0, .24, .12), e); box((0, -.24, .1), (.66, .48, .02), mt, .008, parent=G.clid); box((0, -.24, .088), (.62, .44, .004), li, 0, parent=G.clid)
        for p, z in [((-.325, -.24, .05), (.02, .48, .1)), ((.325, -.24, .05), (.02, .48, .1)), ((0, -.47, .05), (.66, .02, .1)), ((0, -.01, .05), (.66, .02, .1))]: box(p, z, mt, .008, parent=G.clid)
        for i, (x, y, w, d, c, c2) in enumerate([(-.21, .11, .2, .2, '3b4a63', '8d98a8'), (.21, .11, .2, .2, 'b4ae9c', '6d7780'), (-.21, -.12, .2, .2, '6d5a4a', 'c9bda6'), (.21, -.12, .2, .2, '45564a', '9a8f7c')]): folded((x, y, .072), (w, d, .105), [c, c2, c], e, 3, i+11)
        for q in (-1, 1): box((q*.25, -.243, .1), (.05, .012, .04), M('a98a55', .3, .9), .003, parent=e); [ball((q*.318, r_*.228, .02), .02, M('a98a55', .3, .9), e, (.6, .6, .8)) for r_ in (-1, 1)]
        tube([(-.07, -.247, .06), (-.066, -.285, .06), (.066, -.285, .06), (.07, -.247, .06)], .009, M('2a1c12', .6), e)
        r = G.rad = empty((0, 0, .1), e); radio(r)
        G.glow = noshadow(box((0, 0, 0), (.12, .09, .045), M('ff3b2f', .5, emi=.95), .01, parent=r))
BUILD['case'] = b_case
def b_mem():
    with world('mem'):
        ob(mesh('mg', lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=60)), CONC('2a2d33', '1b1e23', .25)); G.cd = []
        for i in range(270):
            c, r = i % 27, i//27; x, y = (c-13)*.42, r*.5; cyl((x, y, .09), .05, .18, 'e9dcc0', n=24); f = noshadow(lathe([(0, 0), (.022, .02), (.026, .045), (.012, .085), (0, .11)], M('ffcf7a', .5, emi=5), (x, y, .19), n=14)); G.cd.append(f)
BUILD['mem'] = b_mem
def b_match():
    with world('match'):
        navy('m'); G.mb_ = Belt(-3.4, 3.4, .5, .62); G.mp = []; G.mc = []; G.ml = []
        for i in range(5):
            x = -2.4+i*1.2; c = ['3f7fbf', '3b9d8f', '6b4427', 'e0a63a', '7a5bb0'][i]; b = Bag(col=c); b.at((x, 0, .615), math.pi/2); G.mc.append(b); p = Person(i, (x, 1.5, 0), -math.pi/2, dress=c); G.mp.append(p); G.ml.append(noshadow(tube([(x, .22, .66), (x, .6, .8), (x, 1.0, .95), (x, 1.33, 1.1)], .013, M('48d08a', .5, emi=.9))))
        G.mq = noshadow(text('?', (0, 1.4, .95), .8, M('ff4d42', .5, emi=.95), ext=.03)); G.mx = noshadow(box((0, 0, .62), (.52, .7, .3), M('ff4d42', .5, emi=.6, a=.25), .03))
BUILD['match'] = b_match
def b_law():
    with world('law'):
        navy('lw'); box((0, 0, .7), (3, 1.6, .08), '7a4b2a', .03); [box((q*1.35, r*.65, .34), (.1, .1, .68), '5e3a20', .01) for q in (-1, 1) for r in (-1, 1)]
        e = G.doc = empty((-.25, 0, .75)); box((0, 0, 0), (.62, .84, .012), 'f7f3e8', .002, parent=e); box((0, .3, .008), (.44, .035, .002), '1b2740', 0, parent=e); box((0, .23, .008), (.3, .022, .002), '1b2740', 0, parent=e); [box((-.02*(i % 2), .13-i*.05, .008), (.48-.04*(i % 2), .011, .002), '8c95a3', 0, parent=e) for i in range(8)]
        ink = M('b8342b', .6); G.ink1 = lathe([(.085, -.001), (.1, -.001), (.1, .001), (.085, .001)], ink, (.16, -.3, .009), parent=e); G.ink2 = text('1990', (.16, -.322, .009), .06, ink, rot=(0, 0, 0), parent=e, ext=.001)
        G.st = empty((.0, -.3, .76)); G.st.location.x = -.09; cyl((0, 0, .03), .1, .05, '3b2416', parent=G.st, bev=.01); lathe([(.02, .05), (.03, .1), (.022, .15), (.045, .21), (.03, .26), (0, .265)], '3b2416', parent=G.st)
        for i, c in enumerate(['7a2f35', '2f4a6d', '3f5a44']): box((.75, .2, .765+i*.07), (.5-.04*i, .36, .065), c, .01)
BUILD['law'] = b_law
def b_bhs():
    with world('bhs'):
        stage('bhs', 'ware', h=3.2, rot=-112, at=(0, -3)); G.xs = []; G.bl = []
        for i, y in enumerate((0, 2.9)): c = CT(); c.root.location = (0, y, 0); G.xs.append(c); b = Belt(-9, 9, .72, .6); b.root.location.y = y; G.bl.append(b)
        G.bs_ = []; rnd = random.Random(3); C = ['c9402f', '3b9d8f', '4a4f59', '2f6fb5', 'e0a63a', '7a5bb0', '27303c', 'c85d8a']
        for i in range(22): b = Bag(col=C[i % 8]); b.root.scale = (1, 1, 1.25); G.bs_.append(b)
BUILD['bhs'] = b_bhs
KP = {}
def pushed(p):
    """how far a curtain (hinge .2 above the bag) must curl so that a bag front p past it does not cut it"""
    if p <= 0: return 0.
    q = round(p, 3)
    if q not in KP:
        KP[q] = 1.16
        for n in range(1, 59):
            k = n*.02; x = z = 0; ok = True
            for A in (14, 28, 46, 66, 82, 88):
                for _ in range(8): x += .46/48*math.sin(math.radians(A)*k); z += .46/48*math.cos(math.radians(A)*k); ok = ok and (z < .197 or x >= p)
            if ok: KP[q] = k; break
    return KP[q]
def bhs(t):
    use('bhs'); [(hide(c.root, False), c.cut(False)) for c in G.xs]
    for j in range(2): G.bl[j].roll(t*.7)
    for j in range(2):
        xs = []
        for i in range(11): x = -9+((t*.7+i*1.63+j*.8) % 17.93); hide(G.bs_[j*11+i].root, x > 8.6 or x < -8.7); G.bs_[j*11+i].at((x, j*2.9, .86)); xs.append(x)
        G.xs[j].spin(t*4); 
        for cx, e in G.xs[j].cur:                                                            # up as long as any of the bag is under it
            k = max(pushed(x+.29-cx) if x-.29-cx < .42 else 1.16*max(0., 1-(x-.71-cx)/.18) for x in xs); curl(e, k*(1 if abs(e.location.y) < .26 else .1))
def b_lab():
    with world('lab'):
        stage('lab', 'old', h=2.5, rot=30, at=(0, -3))
        def table(x, w): box((x, 0, .82), (w, .85, .06), '7a4b2a', .01); [box((x+q*(w/2-.08), r*.35, .4), (.07, .07, .8), '5e3a20', .01) for q in (-1, 1) for r in (-1, 1)]
        table(-1.0, 1.9); table(2.6, .9); ax = (0, math.pi/2, 0); g = empty((-1.0, 0, 1.28)); G.gt = g
        noshadow(lathe([(0, -.42), (.045, -.41), (.05, -.3), (.1, -.05), (.16, .25), (.15, .36), (.07, .43), (0, .44)], GLASSY('d8efe8', .16), rot=ax, parent=g)); G.gl = noshadow(lathe([(0, -.3), (.04, -.28), (.08, -.05), (.13, .25), (.11, .34), (0, .39)], M('7dffb0', .5, emi=.9, a=.35), rot=ax, parent=g)); [cyl((x, 0, (z-.42)/2), .016, z+.42, '3a2a1c', parent=g) for x, z in ((-.3, -.045), (.3, -.148))]; box((0, 0, -.42), (.8, .2, .03), '3a2a1c', .005, parent=g)
        G.cov = box((0, 0, .0), (1.0, .4, .42), M('15171c', .9), .01, parent=g); box((-1.65, .18, .99), (.4, .3, .28), M('7a4b2a', .5), .008); [cyl((-1.75+q*.18, .18, 1.2), .03, .12, M('c99a3f', .3, .9)) for q in (0, 1)]; W_ = M('8f5f42', .35, .9); B_ = M('c99a3f', .3, .9)
        tube([(-1.75, .18, 1.26), (-1.71, .15, 1.38), (-1.58, .06, 1.37), (-1.47, 0, 1.3), (-1.43, 0, 1.28)], .005, W_); tube([(-1.57, .18, 1.26), (-1.53, .17, 1.4), (-1.38, .1, 1.465), (-1.08, .02, 1.47), (-.97, 0, 1.455), (-.95, 0, 1.43)], .005, W_)     # one wire to each metal end of the tube
        cyl((-.43, 0, 0), .022, .035, B_, ax, g); cyl((-.36, 0, 0), .005, .14, B_, ax, g); cyl((-.285, 0, 0), .034, .008, M('b4b8bd', .3, .9), ax, g); cyl((.05, 0, .135), .014, .045, B_, parent=g); cyl((.05, 0, .085), .005, .09, B_, parent=g); cyl((.05, 0, .045), .02, .006, M('b4b8bd', .3, .9), parent=g)
        G.sc_ = empty((2.6, 0, 1.32)); box((0, 0, 0), (.04, .7, .75), '3a2a1c', .01, parent=G.sc_); G.scg = noshadow(box((-.025, 0, 0), (.01, .62, .67), M('8dffb0', .6, emi=.9), 0, parent=G.sc_)); G.scd = noshadow(box((-.025, 0, 0), (.01, .62, .67), M('7f8f80', .8), 0, parent=G.sc_)); box((0, 0, -.42), (.3, .4, .1), '3a2a1c', .01, parent=G.sc_)
        G.lr = [noshadow(tube([(-.5, 0, 0), (2.55, 0, 0)], .008, M('ff6a2a', .5, emi=2))) for _ in range(9)]; G.ro_ = Person(3, (-1.0, -1.0, 0), math.pi/2, who='Business_Male_04')
        G.Xt = empty((1.0, .6, 1.58)); [noshadow(box((0, q*.002, 0), (.16, .11, .84), M('ff6a2a', .5, emi=.95), .006, (0, q*.62, 0), G.Xt)) for q in (-1, 1)]
BUILD['lab'] = b_lab
def lab(t, cover=1, glow=1, scr=0, rays=0, X=0):
    use('lab'); light(d=(-.5, -.75, .8), e=6.0, col='ffe0b0', amb=1.5, sky=('b5b0a0', '9a9688', '7a776c')); hide(G.cov, not cover); hide(G.gl, not glow); hide(G.scg, not scr); hide(G.scd, bool(scr)); hide(G.Xt, not X)
    for i, o in enumerate(G.lr): y, z = (i % 3-1), (i//3-1); hide(o, rays <= 0); ray(o, (-.5, y*.08, 1.3+z*.08), (lerp(-.5, 2.56, rays), lerp(y*.08, y*.27, rays), lerp(1.3+z*.08, 1.32+z*.28, rays)))
def b_73():
    with world('y73'):
        stage('y73', 'subway', h=2.4, rot=-79, at=(0, -1))
        for q in (-1, 1): box((.0, q*.48, 1.08), (.55, .16, 2.16), 'b7a98a', .03); box((-.28, q*.48, 1.3), (.012, .1, 1.3), 'c8643a', .01)
        box((0, 0, 2.2), (.55, 1.12, .2), 'b7a98a', .03); G.b73 = noshadow(box((0, 0, 2.2), (.565, .3, .07), WG('48d08a', .9), .01)); s = G.o73 = Belt(-1.9, 1.9, .72, .6); s.root.location.y = 1.75
        G.x73 = empty((0, 1.75, 0)); m = 'c9bd9f'; box((0, .4, 1.0), (1.3, .08, 1.0), m, .03, parent=G.x73); box((0, -.4, 1.0), (1.3, .08, 1.0), m, .03, parent=G.x73); box((0, 0, 1.45), (1.34, .9, .14), m, .03, parent=G.x73); box((0, 0, .32), (1.3, .86, .6), m, .03, parent=G.x73); box((0, -.445, 1.2), (1.3, .012, .1), 'c8643a', 0, parent=G.x73); [box((0+q*.5, -.44, 1.0), (.1, .02, .1), '3a3228', .02, parent=G.x73) for q in (0,)]
        G.w73 = [Person(i+1, (0, 0, 0), 0, dress=['c8643a', '5b7a4a', '8a5a9a', 'e0a63a'][i]) for i in range(4)]; G.c73 = [case((0, 0, 0), col=c, s=.8) for c in ('8d5a2f', '27303c', '5b7a4a')]; Person(5, (1.3, -1.0, 0), 2.4, dress='2d3a55')
BUILD['y73'] = b_73
