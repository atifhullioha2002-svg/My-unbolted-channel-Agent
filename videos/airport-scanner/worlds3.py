from worlds2 import *
def nightl(k=1.): light(d=(-.4, -.5, .7), e=2.6*k, col='a9c4f5', amb=1.0*k, sky=('3a5482', '24385f', '121f3b'))
WG = lambda c, k=.95: M(c, .5, emi=k)
def b_rwy():
    with world('rwy'):
        ob(mesh('ng', lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=600)), M('1c2430', .8)); box((0, 0, .02), (900, 46, .04), M('2a313b', .7), 0)
        for i in range(-24, 25):
            box((i*18, 0, .05), (8, .5, .02), M('c9d1da', .8), 0)
            for q in (-1, 1): noshadow(ball((i*18, q*22, .5), .35, WG('ffd98a'), n=8))
        G.jet = plane((0, 0, 4), 1., livery='5f7f9f'); rnd = random.Random(2); nj_lights(G.jet)
        for i in range(60): x = -420+i*14; h = rnd.uniform(5, 16); box((x, 230, h/2), (11, 14, h), '222c3a', 0); [noshadow(box((x-3+j*3, 222.9, h*.3+k_*2.6), (1.2, .1, 1.1), WG('ffd98a'), 0)) for j in range(3) for k_ in range(int(h/4)) if rnd.random() < .6]
def nj_lights(e):
    for q in (-1, 1): 
        for i in range(34): noshadow(box((12.4-i*.68, q*2.0, .5), (.24, .04, .34), WG('ffe7ae', .8), .02, parent=e))
        noshadow(ball((-5.2, q*17, .75), .2, WG('ff4d42' if q > 0 else '48e08a'), e, n=8))
BUILD['rwy'] = b_rwy
def b_town():
    with world('town'):
        ob(mesh('tg', lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=900)), M('101a22', .95)); rnd = random.Random(5)
        for i in range(170):
            a = rnd.uniform(0, 6.28); r = 150*rnd.random()**.6; x, y = r*math.cos(a)*1.5, r*math.sin(a); w, d, h = rnd.uniform(7, 11), rnd.uniform(6, 8), rnd.uniform(4, 6); e = empty((x, y, 0)); e.rotation_euler.z = rnd.choice([0, .3, 1.57, 1.87])
            box((0, 0, h/2), (w, d, h), '37424f', .05, parent=e); o = poly([(-w/2-.3, -d/2-.3, h), (w/2+.3, -d/2-.3, h), (w/2+.3, 0, h+3), (-w/2-.3, 0, h+3)], M('222a35', .9), e, .15); o = poly([(-w/2-.3, d/2+.3, h), (w/2+.3, d/2+.3, h), (w/2+.3, 0, h+3), (-w/2-.3, 0, h+3)], M('222a35', .9), e, .15)
            for q in (-1, 1):
                for j in range(2):
                    if rnd.random() < .7: noshadow(box((q*w*.25, (2*j-1)*(d/2+.03), h*.45), (1.3, .08, 1.3), WG('ffd27a'), 0, parent=e))
        for i in range(46): t_ = i/46*6.28; r = 60+40*(i % 3); cyl((r*1.5*math.cos(t_), r*math.sin(t_), 3), .12, 6, '3b4552'); noshadow(ball((r*1.5*math.cos(t_), r*math.sin(t_), 6.2), .55, WG('ffc46b'), n=8))
        for i in range(7): ball((-360+i*120, 340, -30), 90, '16222c', s=(1.2, .6, .9))
        for i in range(420): a = rnd.uniform(0, 6.28); u = rnd.uniform(-.03, .85); r = math.sqrt(1-u*u); noshadow(ball((900*r*math.cos(a), 900*r*math.sin(a), 1500+900*u), rnd.uniform(.9, 1.9), WG('dfe9ff', .8), n=6))
        G.tj = plane((0, 0, 260), 1.6, livery='5f7f9f'); nj_lights(G.tj)
BUILD['town'] = b_town
def case(p, par=None, col='6b4427', s=1.):
    e = empty(p, par); e.scale = (s, s, s); box((0, 0, 0), (.62, .22, .46), M(col, .5), .05, parent=e, seg=4); box((0, 0, 0), (.632, .03, .47), M('c2b49a', .35, .6), .01, parent=e); tube([(-.08, 0, .23), (-.07, 0, .275), (.07, 0, .275), (.08, 0, .23)], .012, '2a1c12', e)
    for x in (-.17, .17): box((x, -.112, .12), (.05, .02, .06), M('c2b49a', .3, .8), .005, parent=e)
    return e
def b_hold():
    with world('hold'):
        box((0, 0, -.05), (9, 3.2, .1), M('7f8a96', .4, .5), 0); [box((x*.8, 0, .006), (.05, 3.2, .01), M('5b6672', .4, .6), 0) for x in range(-5, 6)]
        for i in range(-5, 6): tube([(i*.8, 1.7*math.cos(a*math.pi/12), .35+1.6*math.sin(a*math.pi/12)) for a in range(0, 10)], .035, M('97a3af', .4, .5)); 
        lathe([(1.76, -4.4), (1.76, 4.4)], M('6d7884', .5, .3), (0, 0, .35), (0, math.pi/2, 0), a0=math.pi/2, a1=math.pi*1.02); G.hc = case((0, -.55, .24)); rnd = random.Random(9); C = ['3f5570', '27303c', '4a5a4a', '5c4a5e', '7a2f35', '44505c', '39536b']
        for i in range(-4, 5):
            for j, (y, z) in enumerate([(-.55, .24), (.0, .24), (.0, .72), (.55, .24), (.55, .72), (.55, 1.2)]):
                if i == 0 and j == 0: continue
                box((i*.72+rnd.uniform(-.02, .02), y, z), (.64, .3+rnd.uniform(0, .12), .47), M(rnd.choice(C), .6), .05)
BUILD['hold'] = b_hold
def b_case():
    with world('case'):
        navy('cs'); box((0, 0, -.06), (3.2, 2, .1), '2b3b57', .03); G.cx = e = empty((0, 0, .02)); mt = M('6b4427', .5); li = M('8d7a63', .9)
        for p, z in [((0, 0, .01), (.66, .48, .02)), ((-.325, 0, .06), (.02, .48, .12)), ((.325, 0, .06), (.02, .48, .12)), ((0, -.235, .06), (.66, .02, .12)), ((0, .235, .06), (.66, .02, .12))]: box(p, z, mt, .008, parent=e)
        G.clid = empty((0, .24, .12), e); box((0, -.24, .1), (.66, .48, .02), mt, .008, parent=G.clid); box((0, -.24, .088), (.62, .44, .004), li, 0, parent=G.clid)
        for p, z in [((-.325, -.24, .05), (.02, .48, .1)), ((.325, -.24, .05), (.02, .48, .1)), ((0, -.47, .05), (.66, .02, .1)), ((0, -.01, .05), (.66, .02, .1))]: box(p, z, mt, .008, parent=G.clid)
        for i, (x, y, w, d, c) in enumerate([(-.2, .1, .2, .2, '3b4a63'), (.21, .11, .2, .18, 'a7a294'), (-.21, -.12, .19, .2, '6d5a4a'), (.21, -.12, .2, .2, '45564a')]): box((x, y, .065), (w, d, .09), M(c, .95), .03, parent=e, seg=3)
        r = G.rad = empty((0, 0, .1), e); box((0, 0, 0), (.3, .2, .07), M('23262b', .4), .012, parent=r)
        for q in (-1, 1): cyl((q*.095, -.02, .036), .055, .008, M('4a4f57', .4, .5), parent=r); cyl((q*.095, -.02, .041), .03, .004, '2d3138', parent=r)
        box((0, -.02, .036), (.075, .1, .006), M('6d7681', .3), .004, parent=r); box((0, .07, .036), (.26, .025, .006), M('b9c0c8', .3, .5), .003, parent=r); [box((-.1+i*.04, -.092, .037), (.028, .012, .012), 'c9ced4', .003, parent=r) for i in range(6)]; tube([(-.13, .085, .03), (.12, .085, .03)], .004, M('c9ced4', .3, .8), r)
        [noshadow(o) for o in r.children]; G.glow = noshadow(box((0, 0, 0), (.12, .09, .045), M('ff3b2f', .5, emi=.95), .01, parent=r))
BUILD['case'] = b_case
def b_mem():
    with world('mem'):
        ob(mesh('mg', lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=60)), M('10192b', .35)); G.cd = []
        for i in range(270):
            c, r = i % 27, i//27; x, y = (c-13)*.42, r*.5; cyl((x, y, .09), .05, .18, 'fff0d2', n=12); f = noshadow(lathe([(0, 0), (.022, .02), (.026, .045), (.012, .085), (0, .11)], WG('ffc766'), (x, y, .19), n=8)); G.cd.append(f)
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
        floor('bf', M('8b939c', .6)); noshadow(box((0, 6, 3), (50, .2, 7), 'a9b3bc', 0)); [box((x*4, 5.7, 3), (.3, .3, 6), '7a8794', .02) for x in range(-5, 6)]; G.xs = []; G.bl = []
        for i, y in enumerate((0, 2.9)): c = CT(); c.root.location = (0, y, 0); G.xs.append(c); b = Belt(-9, 9, .72, .6); b.root.location.y = y; G.bl.append(b)
        G.bs_ = []; rnd = random.Random(3); C = ['c9402f', '3b9d8f', '4a4f59', '2f6fb5', 'e0a63a', '7a5bb0', '27303c', 'c85d8a']
        for i in range(22): b = Bag(col=C[i % 8]); b.root.scale = (1, 1, 1.25); G.bs_.append(b)
        for x in range(-4, 5): box((x*4, 1.45, 5.6), (.2, 9, .2), '7a8794', .01); noshadow(box((x*4+2, 1.45, 5.4), (.3, 6, .06), WG('fff4dc', .9), 0))
BUILD['bhs'] = b_bhs
def bhs(t):
    use('bhs'); [(hide(c.root, False), c.cut(False)) for c in G.xs]
    for j in range(2): G.bl[j].roll(t*.7)
    for j in range(2):
        xs = []
        for i in range(11): x = -9+((t*.7+i*1.63+j*.8) % 17.93); hide(G.bs_[j*11+i].root, x > 8.6 or x < -8.7); G.bs_[j*11+i].at((x, j*2.9, .86)); xs.append(x)
        G.xs[j].spin(t*4); 
        for cx, e in G.xs[j].cur: d = min(abs(x-cx) if x > cx-.36 else 9 for x in xs); e.rotation_euler.y = -1.15*max(0, 1-d/.36)
def b_lab():
    with world('lab'):
        box((0, 0, -.05), (12, 9, .1), M('6b4327', .6), 0); [box((0, -4+i*.4, .001), (12, .012, .004), '4a2d19', 0) for i in range(21)]; noshadow(box((0, 3.2, 2), (14, .2, 4.4), '6f7f6b', 0)); box((0, 3.08, .5), (14, .06, 1.0), '5a3a22', .01); noshadow(box((-5, 0, 2), (.2, 9, 4.4), '6f7f6b', 0)); noshadow(box((5.6, 0, 2), (.2, 9, 4.4), '6f7f6b', 0))
        def table(x, w): box((x, 0, .82), (w, .85, .06), '7a4b2a', .01); [box((x+q*(w/2-.08), r*.35, .4), (.07, .07, .8), '5e3a20', .01) for q in (-1, 1) for r in (-1, 1)]
        table(-1.0, 1.9); table(2.6, .9); ax = (0, math.pi/2, 0); g = empty((-1.0, 0, 1.28)); G.gt = g
        noshadow(lathe([(0, -.42), (.045, -.41), (.05, -.3), (.1, -.05), (.16, .25), (.15, .36), (.07, .43), (0, .44)], M('bfe6d8', .08, a=.25, spec=.8), rot=ax, parent=g)); G.gl = noshadow(lathe([(0, -.3), (.04, -.28), (.08, -.05), (.13, .25), (.11, .34), (0, .39)], M('7dffb0', .5, emi=.9, a=.35), rot=ax, parent=g)); [cyl((q*.3, 0, -.24), .016, .42, '3a2a1c', parent=g) for q in (-1, 1)]; box((0, 0, -.42), (.8, .2, .03), '3a2a1c', .005, parent=g)
        G.cov = box((0, 0, .0), (1.0, .4, .42), M('15171c', .9), .01, parent=g); box((-1.65, .18, 1.0), (.4, .3, .28), '8d5a2f', .015); [cyl((-1.75+q*.18, .18, 1.2), .03, .12, M('c99a3f', .3, .9)) for q in (0, 1)]; [tube([(-1.75+.18*q, .18, 1.26), (-1.6+.18*q, .1, 1.42-.1*q), (-1.42, .05*q, 1.35), (-1.42+q*.9, 0, 1.3)], .008, 'b5652e') for q in (0, 1)]
        G.sc_ = empty((2.6, 0, 1.32)); box((0, 0, 0), (.04, .7, .75), '3a2a1c', .01, parent=G.sc_); G.scg = noshadow(box((-.025, 0, 0), (.01, .62, .67), M('8dffb0', .6, emi=.9), 0, parent=G.sc_)); G.scd = noshadow(box((-.025, 0, 0), (.01, .62, .67), M('7f8f80', .8), 0, parent=G.sc_)); box((0, 0, -.42), (.3, .4, .1), '3a2a1c', .01, parent=G.sc_)
        G.lr = [noshadow(tube([(-.5, 0, 0), (2.55, 0, 0)], .008, M('ff6a2a', .5, emi=2))) for _ in range(9)]; G.ro_ = Person(3, (-1.0, -1.0, 0), math.pi/2, dress='2a2c33', beard=True)
        for i in range(5): box((.3+i*.32, 3.0, 1.75), (.22, .1, .3+.05*(i % 3)), ['8d3b52', '2f4a6d', '7a5a2a', '3f5a44', '5c3a5e'][i], .01); 
        box((.95, 2.98, 1.55), (1.9, .25, .05), '5a3a22', .01)
        G.Xt = noshadow(text('X', (1.0, .6, 1.58), 1.0, M('ff6a2a', .5, emi=.95), ext=.06)); G.Xq = noshadow(text('X = unknown', (1.0, .6, 1.08), .2, M('ffffff', .5, emi=.9), ext=.01))
BUILD['lab'] = b_lab
def lab(t, cover=1, glow=1, scr=0, rays=0, X=0):
    use('lab'); light(d=(-.5, -.75, .8), e=3.0, col='ffe0b0', amb=.95, sky=('b5b0a0', '9a9688', '7a776c')); hide(G.cov, not cover); hide(G.gl, not glow); hide(G.scg, not scr); hide(G.scd, bool(scr)); hide(G.Xt, not X); hide(G.Xq, X < 2)
    for i, o in enumerate(G.lr): y, z = (i % 3-1), (i//3-1); hide(o, rays <= 0); ray(o, (-.5, y*.08, 1.3+z*.08), (lerp(-.5, 2.56, rays), lerp(y*.08, y*.27, rays), lerp(1.3+z*.08, 1.32+z*.28, rays)))
def b_73():
    with world('y73'):
        floor('f73', TILE('d9b98a', 'b08a5a', .8, .4)); noshadow(box((4, 4.5, 2), (60, .2, 4.6), 'd8c49a', 0)); [noshadow(box((4, 4.38, .7+i*.22), (60, .03, .2), ['c8643a', 'e0a63a', '7a4b2a'][i], 0)) for i in range(3)]
        for q in (-1, 1): box((.0, q*.48, 1.08), (.55, .16, 2.16), 'b7a98a', .03); box((-.28, q*.48, 1.3), (.012, .1, 1.3), 'c8643a', .01)
        box((0, 0, 2.2), (.55, 1.12, .2), 'b7a98a', .03); G.b73 = noshadow(box((0, 0, 2.2), (.565, .3, .07), WG('48d08a', .9), .01)); s = G.o73 = Belt(-1.9, 1.9, .72, .6); s.root.location.y = 1.75
        G.x73 = empty((0, 1.75, 0)); m = 'c9bd9f'; box((0, .4, 1.0), (1.3, .08, 1.0), m, .03, parent=G.x73); box((0, -.4, 1.0), (1.3, .08, 1.0), m, .03, parent=G.x73); box((0, 0, 1.45), (1.34, .9, .14), m, .03, parent=G.x73); box((0, 0, .32), (1.3, .86, .6), m, .03, parent=G.x73); box((0, -.445, 1.2), (1.3, .012, .1), 'c8643a', 0, parent=G.x73); [box((0+q*.5, -.44, 1.0), (.1, .02, .1), '3a3228', .02, parent=G.x73) for q in (0,)]
        G.w73 = [Person(i+1, (0, 0, 0), 0, dress=['c8643a', '5b7a4a', '8a5a9a', 'e0a63a'][i]) for i in range(4)]; G.c73 = [case((0, 0, 0), col=c, s=.8) for c in ('8d5a2f', '27303c', '5b7a4a')]; Person(5, (1.3, -1.0, 0), 2.4, dress='2d3a55')
BUILD['y73'] = b_73
