from worlds import *
def hall(t, x=None, roll=None, bag=True):
    use('hall'); s = G.s; hide(s.front, False); hide(s.top, False); hide(s.hoods, False); hide(G.gate, False); hide(G.of2.root, False)
    hide(G.op.root, False); x = -2.3+(t % 40)*.25 if x is None else x; hide(G.b.root, not bag); G.b.at((x, 0, .835)); s.bagx(x if bag else 9); s.belt.roll(x if roll is None else roll); G.s2.belt.roll(0); G.op.pose('sit'); G.op.pose('reach', k=.75); hide(G.pax.root, True)
    for i, p in enumerate(G.q): hide(p.root, False); p.pose(look=.25*math.sin(t*.7+i*2))
    G.of2.pose(look=.2*math.sin(t*.5))
@sh(0)
def a(t, a, b): hall(t, -2.35+t*.23); shot(t, 0, b, [-.3, .2, 1.1, -40, 17, 10.5, 38], [0, 0, 1.0, -24, 13, 6.4, 38]); label(t, 'X-ray scanner', (0, -.5, 1.42), 230, -150, 3.0, b)
@sh(4.75)
def a(t, a, b): x = -1.75+(t-a)*.42; hall(t, x); shot(t, a, b, [-1.0, 0, .92, -52, 16, 2.6, 34], [-.9, 0, .92, -38, 14, 2.2, 34])
@sh(6.7)
def a(t, a, b): use('pic'); nl(); G.wipe(0); look(0, 0, .1, lerp(-7, 5, lin(t, a, b)), 2, 4.6, 42); tag(t, 'NOT A PHOTO', wt('take', 8), b)
@sh(10.55)
def a(t, a, b):
    ghost(t); m = G.m; m.beam(1); G.gb.at((lerp(-.32, .12, lin(t, a, b)), 0, .835)); shot(t, a, b, [0, 0, .98, -46, 16, 2.5, 34], [0, 0, .98, -22, 12, 2.0, 34]); label(t, 'Shadows land here', (0, .36, 1.2), 330, -110, wt('shadows', a), b)
def ghost(t, cut=True):
    use('mach'); G.m.cut(cut, cut); hide(G.m.belt.root, False); hide(G.mb.root, True); hide(G.gb.root, False); G.m.bagx(9); G.m.belt.roll(0); hide(G.m.back, False); G.m.root.location = (0, 0, 0)
    for r in G.ray: hide(r, True)
    G.m.lit(lambda k: False); m = G.m
    for g in (m.front, m.hf, m.top, m.ht, m.back): g.location = (0, 0, 0)          # nothing stays from an earlier shot
    m.__dict__.setdefault('slit0', m.slit.material_slots[0].material); paint(m.slit, m.slit0)
@sh(14.9)
def a(t, a, b):
    ghost(t); G.m.beam(1); G.gb.at((0, 0, .835)); shot(t, a, b, [0, 0, .9, -16, 24, 1.5, 36], [0, .03, .95, 8, 16, 1.25, 36])
@sh(19.25)
def a(t, a, b): use('pic'); nl(); G.wipe(sm(t, wt('made', a)-1.3, wt('made', a)+.5)); shot(t, a, b, [0, 0, .1, 6, 3, 4.6, 42], [.1, 0, .15, -4, 3, 3.6, 42])
@sh(25.0)
def a(t, a, b):
    k = sm(t, a, a+1.6); hall(t, -1.9, 0); G.b.at((-1.9, lerp(-.28, 0, k), lerp(1.02, .835, k))); hide(G.q[0].root, True); hide(G.pax.root, False); y_ = lerp(-.28, 0, k); kr = 1-sm(t, a+1.7, a+2.6); G.pax.at((-1.9, lerp(-.92, -.66, k)-.12*(1-kr), 0), math.pi/2).pose('reach', k=.95*kr, look=.12); G.pax.grab((-1.72, y_-.17, G.b.root.location.z+.1), (-2.08, y_-.17, G.b.root.location.z+.1), kr); shot(t, a, b, [-1.65, -.2, 1.12, -60, 13, 4.3, 36], [-1.6, -.2, 1.12, -38, 13, 4.0, 36])
@sh(28.1)
def a(t, a, b): tubeset(t, 1, 1); shot(t, a, b, [0, 0, 1.35, -14, 6, 4.6, 40], [.2, 0, 1.3, 8, 6, 3.8, 40])
def tubeset(t, e, x, hot=1):
    use('tube'); nl(); electrons(t, e); bursts(t, x); hide(G.fil, not hot); hide(G.filc, bool(hot)); hide(G.tgt, x <= 0); G.fil.scale = (1, 1, 1)
@sh(30.15)
def a(t, a, b): use('pic'); nl(); G.wipe(1.1); shot(t, a, b, [-.55, 0, .1, -5, 0, 2.4, 42], [.7, 0, .35, 5, 0, 2.0, 42])
@sh(33.75)
def a(t, a, b):
    use('open'); G.ob.open(1); hide(G.ob.it['laptop'], True); hide(G.ob.it['book'], True); [hide(G.ob.it[n], True) for n in ('keys', 'cable')]; shot(t, a, b, [.05, .05, 0, -22, 44, 1.2, 34], [.13, .1, -.02, -12, 48, .55, 34]); label(t, 'Cheese', G.ob.it['cheese'].matrix_world @ Vector((0, 0, .03)), -230, -130, wt('cheese', a)-.1, b)
@sh(36.05)
def a(t, a, b): ct(t); G.ct.spin(t*2.6); shot(t, a, b, [0, 0, 1, -46, 14, 5.2, 34], [0, 0, 1, -30, 12, 4.2, 34])
def b_ct():
    with world('ct'):
        stage('ct', 'airport', h=2.0, rot=-30, at=(0, -3)); G.ct = CT(); G.cb = Bag(col='c9402f'); G.cg = Bag(ghostly=True); G.cgi = items(False, G.cg.root)
BUILD['ct'] = b_ct
def ct(t, x=None, cut=True, g=False):
    use('ct'); x = -.25+.1*math.sin(t) if x is None else x; hide(G.ct.ends, False); [hide(e, False) for _, e in G.ct.cur]; G.cb.root.scale = (1, 1, 1); G.ct.cut(cut); G.ct.spin(0); hide(G.cb.root, g); hide(G.cg.root, not g); (G.cg if g else G.cb).at((x, 0, .835)); G.ct.bagx(x); G.ct.belt.roll(x)
@sh(39.35)
def a(t, a, b):
    use('open'); hide(G.ob.it['laptop'], False); hide(G.ob.it['book'], False); [hide(G.ob.it[n], True) for n in ('keys', 'cable')]; G.ob.open(1-sm(t, a+.5, b)); shot(t, a, b, [0, .04, .02, -30, 34, 1.35, 34], [0, .02, .02, -20, 30, 1.25, 34]); label(t, 'Laptop stays in', G.ob.it['laptop'].matrix_world @ Vector((.05, -.03, .01)), 330, -170, a+.1, b-.7)
