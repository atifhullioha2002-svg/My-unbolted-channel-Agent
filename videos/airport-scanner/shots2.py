from shots1 import *
def wv(t, vis=1, xr=1, k1=1., k2=1.):
    if 'wave' in COL: paint(G.w1, M('ffd76a', .5, emi=2.6)); hide(G.lamp, False)
    use('wave'); nl(); hide(G.lamp, not vis); hide(G.w1, not vis); hide(G.w2, not xr); wave(G.w1, -2.4, lerp(-2.35, 2.3, k1), 0, 1.2, 1.15, .24, t*5); wave(G.w2, -2.28, lerp(-2.25, 2.3, k2), 0, 2.15, .2, .13, t*9)
def onw(t, x, z, lam, amp, w): return (x, 0, z+amp*math.sin(2*math.pi*x/lam-t*w))   # a point that stays on the moving wave
L1 = lambda t, x: onw(t, x, 1.2, 1.15, .24, 5); L2 = lambda t, x: onw(t, x, 2.15, .2, .13, 9)
def pp(on): hide(G.pp.root, not on)
@sh(53.0)
def a(t, a, b): wv(t, 0, 1, 1, sm(t, a, a+1.5)); pp(0); shot(t, a, b, [-.6, 0, 1.9, -22, 6, 5.6, 40], [-.3, 0, 1.9, -12, 5, 5.0, 40]); tag(t, 'WHAT IS AN X-RAY?', a+.2, b)
@sh(55.6)
def a(t, a, b): wv(t, 1, 0, sm(t, a, a+1.8)); pp(0); shot(t, a, b, [-1.2, 0, 1.1, -26, 9, 4.4, 40], [-.4, 0, 1.15, -12, 7, 4.8, 40]); label(t, 'Visible light', L1(t, 0), 120, -190, wt('light', a)+.2, b, (0, 0, 1.4))
@sh(60.2)
def a(t, a, b): wv(t); pp(0); shot(t, a, b, [-.5, 0, 1.65, -8, 5, 5.6, 40], [.1, 0, 1.7, 4, 5, 5.0, 40]); label(t, 'Light: long waves', L1(t, .8), 200, 190, a+.4, b, (.8, 0, 1.0)); label(t, 'X-rays: short waves', L2(t, .8), 200, -170, wt('shorter', a), b, (.8, 0, 2.28))
@sh(63.95)
def a(t, a, b): wv(t, 0, 1); pp(1); wave(G.w2, -2.28, 2.3, 0, 1.66, .2, .13, t*9); G.pp.at((2.7, 0, 0), math.pi).pose(look=.35*math.sin(t*3)); shot(t, a, b, [2.1, 0, 1.55, -32, 5, 2.4, 36], [2.2, 0, 1.6, -24, 5, 2.0, 36])
def slabs(t, which, xr=1, vis=0, thru=lambda i: 1, front=None):
    use('slab'); nl()
    for n, e in G.sl.items(): hide(e, n not in which)
    F = 9.; f = -2.6+(t*0)
    for i, r in enumerate(G.r1):
        y, z = -.5+.2*(i % 6), .8+.38*(i//6); on = xr and True; hide(r, not on); end = -2.6+4.9*(1 if front is None else front)
        ray(r, (-2.65, y, z), (min(end, 2.3 if thru(i) else which_x(which)), y, z))
    for i, r in enumerate(G.r2): hide(r, not vis); y, z = -.4+.4*(i % 3), .9+.3*(i//3); ray(r, (-2.65, y, z), (min(-2.6+4.9*(1 if front is None else front), which_x(which)-.05), y, z))
def which_x(w): return min(G.sl[n].location.x for n in w)
@sh(65.4)
def a(t, a, b):
    for n, x in [('cloth', -.9), ('plastic', 0), ('skin', .9)]: 
        if 'slab' in COL: G.sl[n].location.x = x
    slabs(t, ('cloth', 'plastic', 'skin'), 1, 0, front=sm(t, a+.2, a+2.4)); shot(t, a, b, [-.2, 0, 1.2, -38, 14, 6.0, 38], [0, 0, 1.2, -52, 13, 5.2, 38])
    for n, s, w, dx in [('cloth', 'Cloth', 'cloth', -70), ('plastic', 'Plastic', 'plastic', 0)]: label(t, s, G.sl[n].location+Vector((0, 0, .72)), dx, -110, wt(w, a)-.1, b)
@sh(72.8)
def a(t, a, b):
    k = 1 if 'slab' not in COL else 0
    use('slab'); G.sl['wood'].location.x = 0; slabs(t, ('wood',)); w = G.sl['wood']; hide(G.sl['steel'], False); G.sl['steel'].location = (0, 2.2, 1.2); G.sl['wood'].location = (0, -.0, 1.2)
    st = wt('soak', a); m = t > st-.4; hide(G.sl['wood'], m); G.sl['steel'].location = (0, 0 if m else 6, 1.2); hide(G.sl['steel'], not m)
    slabs_r(t, (lambda i: i % 9 == 4) if m else (lambda i: i % 6 != 2), 0); shot(t, a, b, [-.1, 0, 1.2, -40, 14, 5.4, 38], [.2, 0, 1.2, -56, 12, 4.8, 38]); label(t, 'Dense steel', (0, 0, 1.92), 180, -120, st, b)
def slabs_r(t, thru, x):
    for r in G.r2: hide(r, True)
    for i, r in enumerate(G.r1): y, z = -.5+.2*(i % 6), .8+.38*(i//6); hide(r, False); ray(r, (-2.65, y, z), (2.3 if thru(i) else x-.05, y, z))
@sh(79.0)
def a(t, a, b):
    use('slab'); nl(); 
    for n, e in G.sl.items(): hide(e, n != 'cloth')
    G.sl['cloth'].location = (0, 0, 1.2); slabs_r(t, lambda i: True, 0); shot(t, a, b, [.5, 0, 1.2, 40, 14, 5.0, 38], [.4, 0, 1.2, 50, 12, 4.6, 38]); label(t, 'Thin cloth', (0, 0, 1.92), -180, -120, a+.1, b)
@sh(81.3)
def a(t, a, b): use('hand'); nl(); shot(t, a, b, [0, 0, 1.75, -16, 3, 7.0, 34], [0, 0, 1.95, -4, 3, 5.6, 34])
@sh(84.45)
def a(t, a, b): use('hand'); nl(); shot(t, a, b, [-.1, 0, 2.0, 20, 4, 3.4, 34], [.05, 0, 2.2, 8, 4, 3.0, 34]); label(t, 'Bone', (-.125, 0, 2.0), -330, -150, a+.1, b); label(t, 'Skin and muscle', (.42, -.05, 1.75), 300, 170, wt('skin', a), b)
def wl(t, sheet, book):
    use('wall'); light(d=(-.5, -.75, .9), e=4.6, amb=1.05, col='ffe2b8'); hide(G.sheet, not sheet); hide(G.bk, not book)
    for i in range(3): hide(G.__dict__[f'sa{i}'], i > 0 or not sheet)
    hide(G.sb, not book)
@sh(87.45)
def a(t, a, b): wl(t, 1, 0); G.sheet.location.y = .7; shot(t, a, b, [-.6, .6, 1.0, -26, 9, 6.6, 38], [-.3, .8, 1.05, -16, 8, 5.6, 38]); label(t, 'Faint shadow', (.3, 2.27, 1.6), 260, -170, wt('faint', a), b)
@sh(91.2)
def a(t, a, b): wl(t, 1, 1); shot(t, a, b, [.6, 1, 1.05, -22, 9, 4.6, 38], [.8, 1, 1.05, -12, 8, 4.2, 38]); label(t, 'Dark shadow', (2.05, 2.27, 1.6), 100, -170, wt('dark', a), b)
@sh(92.95)
def a(t, a, b): ghost(t); G.m.beam(1); G.gb.at((lerp(-.6, .3, lin(t, a, b)), 0, .835)); shot(t, a, b, [0, 0, 1.0, 30, 20, 3.0, 34], [0, 0, 1.0, 10, 15, 2.2, 34])
@sh(97.3)
def a(t, a, b): use('pic'); nl(); G.wipe(0); shot(t, a, b, [0, 0, .1, -8, 0, 4.0, 42], [0, 0, .1, 2, 0, 3.4, 42]); label(t, 'Laptop', (-.45, -.01, .55), -330, -170, a+.2, b-.1); label(t, 'Shoes', (.8, -.01, -.27), 280, 130, a+.6, b-.1)
# ---- the machine, step by step
@sh(100.1)
def a(t, a, b): hall(t, -2.4+(t-a)*.3); hide(G.op.root, True); hide(G.of2.root, True); shot(t, a, b, [-1.5, 0, 1, -34, 14, 3.6, 38], [-1.3, 0, 1, -26, 14, 3.3, 38])
def mach(t, x, cf=True, ct_=True, gb=False, beam=0):
    ghost(t); m = G.m; m.cut(cf, ct_); hide(G.gb.root, not gb); hide(G.mb.root, gb); (G.gb if gb else G.mb).at((x, 0, .835)); m.bagx(x); m.belt.roll(x); m.beam(beam)
    for g in (m.front, m.hf, m.top, m.ht, m.back): g.location = (0, 0, 0)
    paint(m.srcb, M('58626e', .35, .5))
@sh(101.6)
def a(t, a, b):
    mach(t, -1.7, False, False); k = sm(t, a, a+1.5); m = G.m; m.front.location = m.hf.location = (0, -1.1*k, 0); m.top.location = m.ht.location = (0, 0, .75*k); m.back.location = (0, .7*k, 0); shot(t, a, b, [0, 0, 1.0, -64, 18, 6.0, 38], [0, 0, 1.1, -54, 18, 6.6, 38])
@sh(103.4)
def a(t, a, b): x = lerp(-1.8, -.75, lin(t, a, b)); mach(t, x, True, True); shot(t, a, b, [-1.1, 0, .95, -42, 17, 3.6, 36], [-.7, 0, .95, -30, 16, 3.2, 36]); tag(t, 'STEP 1: THE BELT', a+.1, b)
@sh(107.0)
def a(t, a, b): x = lerp(-1.75, -1.25, lin(t, a, b)); mach(t, x, False, False); shot(t, a, b, [-1.2, 0, .98, -74, 14, 1.9, 38], [-1.2, 0, .98, -62, 12, 1.6, 38]); label(t, 'Lead curtains', (-1.15, .15, 1.1), 330, -190, wt('curtains', a)-.2, b)
@sh(109.9)
def a(t, a, b): mach(t, 0, True, True, True, 1); G.m.bagx(9); shot(t, a, b, [0, 0, 1.0, -8, 12, 4.4, 38], [0, 0, 1.0, 6, 12, 4.0, 38]); label(t, 'X-rays stay inside', (0, .3, 1.25), 330, -170, a+.2, b)
@sh(112.15)
def a(t, a, b): mach(t, -1.9); paint(G.m.srcb, M(OR, .4, emi=.7)); hide(G.m.front, True); shot(t, a, b, [0, -.2, .8, -30, 12, 3.2, 36], [0, -.3, .62, -22, 10, 1.7, 36]); tag(t, 'STEP 2: THE X-RAY TUBE', a+.1, b+.0); label(t, 'X-ray tube', (.05, -.41, .55), 280, 130, a+.9, b)
@sh(115.15)
def a(t, a, b): k = sm(t, wt('throws', a)-.2, b-.2); tubeset(t, k, 0); shot(t, a, b, [-.55, 0, 1.47, 40, 9, 2.3, 38], [-.4, 0, 1.47, 26, 7, 2.0, 38]); label(t, 'Heated wire', (-.62, -.05, 1.58), -190, -210, wt('heated', a), b); label(t, 'Electrons', (min(-.25, 1.14*k-.62), -.06, 1.43), 250, -230, wt('electrons', a)-.6, b, hold=(-.25, -.06, 1.5))
@sh(118.75)
def a(t, a, b): tubeset(t, 1, 0); electrons(t, 1, 1.7); shot(t, a, b, [-.2, 0, 1.45, -8, 5, 3.0, 38], [.15, 0, 1.45, 4, 5, 2.4, 38]); label(t, 'Metal target', (.6, -.2, 1.6), 260, -220, wt('metal', a)-.7, b)
@sh(122.15)
def a(t, a, b): k = sm(t, wt('bursts', a)-.5, wt('bursts', a)+.6); tubeset(t, 1, k); electrons(t, 1, 1.7); shot(t, a, b, [.4, 0, 1.4, 12, 4, 2.0, 38], [.4, 0, 1.1, 0, 5, 3.4, 38]); label(t, 'X-rays', (.28, -.1, .85), 640, 40, wt('bursts', a)+.6, b)
@sh(129.1)
def a(t, a, b):
    mach(t, -1.9, beam=0); hide(G.m.belt.root, True); k = sm(t, wt('thin', a)-.2, wt('thin', a)+.5); G.m.beam(1 if k > .3 else 0); paint(G.m.slit, M(OR, .4, emi=2)); shot(t, a, b, [0, -.28, .6, -34, 30, 1.0, 36], [0, -.2, .75, -26, 20, 1.35, 36]); tag(t, 'STEP 3: THE FAN BEAM', a+.1, b); label(t, 'Narrow slot', (0, -.285, .63), 300, -150, wt('slot', a)-.3, b)
@sh(133.9)
def a(t, a, b): mach(t, -1.9, beam=1); hide(G.m.belt.root, False); shot(t, a, b, [0, 0, 1.0, -34, 12, 2.9, 36], [0, 0, 1.0, -26, 11, 2.6, 36]); label(t, 'Flat sheet of X-rays', (0, 0, 1.1), 420, -120, a+.2, b)
@sh(136.05)
def a(t, a, b): mach(t, lerp(-.45, .1, lin(t, a, b)), gb=True, beam=1); G.m.bagx(9); shot(t, a, b, [0, 0, .95, -24, 10, 2.5, 36], [0, .05, .95, -8, 8, 2.0, 36])
def ldet(on):
    for d in G.m.det: paint(d, M(OR, .4, emi=.9) if on else M('2a8f74', .4))
@sh(140.4)
def a(t, a, b): mach(t, -1.9, beam=1); ldet(t > a+1.0); shot(t, a, b, [0, .1, 1.05, -34, 11, 2.4, 36], [0, .15, 1.08, -20, 9, 2.0, 36]); tag(t, 'STEP 4: THE DETECTORS', a+.1, a+5.2); label(t, 'L-shaped detector strip', (0, .36, 1.3), 330, -110, wt('strip', a), b)
@sh(149.1)
def a(t, a, b):
    mach(t, .02, gb=True, beam=1); G.m.bagx(9); G.m.lit(lambda k: (round(k*32)+int(t*7.5+1e-4)) % 7 < 2); shot(t, a, b, [0, .1, 1.05, -24, 8, 1.7, 38], [0, .12, 1.07, -12, 7, 1.55, 38]); label(t, 'Many X-rays: easy path', (0, .1, 1.33), 330, -20, wt('lot', a), b); label(t, 'Few: something dense', (0, .36, .92), 330, 210, wt('few', a)-.1, b)
