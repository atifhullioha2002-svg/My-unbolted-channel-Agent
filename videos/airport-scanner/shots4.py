from shots3 import *
from worlds2 import *
@sh(279.95)
def a(t, a, b): mach(t, lerp(-.5, .1, lin(t, a, b)), gb=True, beam=1); G.m.bagx(9); shot(t, a, b, [0, .05, .98, 24, 12, 2.7, 36], [0, .05, .98, 12, 10, 2.4, 36]); tag(t, 'OLD: ONE OR TWO ANGLES', a+.1, b)
@sh(283.55)
def a(t, a, b): ct(t, lerp(-.5, .1, lin(t, a, b)), g=True); G.ct.spin(t*3.2); shot(t, a, b, [0, 0, 1, -40, 13, 4.6, 36], [0, 0, 1, -24, 11, 3.6, 36]); tag(t, 'NEW: EVERY ANGLE', a+.3, b)
@sh(287.6)
def a(t, a, b): ct(t, -2.4+(t-a)*.35, cut=False); G.ct.spin(0); shot(t, a, b, [-.4, 0, 1, -34, 13, 6.0, 36], [-.4, 0, 1, -22, 12, 5.2, 36]); card(t, 'CT', 'Computed Tomography', 'scans from every direction', wt('computed', a)-.5, b)
def b_hosp():
    with world('hosp'):
        stage('hosp', 'ward', h=2.6, rot=-45, at=(0, -1.8)); g = empty((0, .6, 1.15)); lathe([(.42, -.32), (1.0, -.38), (1.1, -.28), (1.1, .28), (1.0, .38), (.42, .32), (.42, -.32)], M('f3f6f8', .3), rot=(math.pi/2, 0, 0), parent=g, n=56); G.hr = empty((0, 0, 0), g); lathe([(.4, -.05), (.42, -.05), (.42, .05), (.4, .05), (.4, -.05)], M('4a5a6c', .4), rot=(math.pi/2, 0, 0), parent=G.hr, n=48)
        box((0, .6, .12), (1.7, .7, .24), 'dfe6ea', .04); G.hb = empty((0, 0, 0)); box((0, -.6, .86), (.46, 2.2, .07), 'eef2f5', .03, parent=G.hb); box((0, -1.1, .42), (.4, .9, .8), 'c9d3da', .05); p = Person(3, (0, 0, 0), 0, parent=G.hb, who='Male_Adult_12'); p.root.rotation_euler = (0, -math.pi/2, -math.pi/2); p.root.location = (0, -1.5, 1.02); p.pose()
BUILD['hosp'] = b_hosp
@sh(291.4)
def a(t, a, b): use('hosp'); G.hb.location.y = lerp(-.35, .35, lin(t, a, b)); G.hr.rotation_euler.y = t*3; shot(t, a, b, [0, 0, 1.05, -42, 14, 5.4, 36], [0, .1, 1.05, -30, 13, 4.8, 36]); tag(t, 'HOSPITAL CT', a+.2, b)
@sh(294.55)
def a(t, a, b): ct(t, 9); hide(G.ct.ends, True); [hide(e, True) for x, e in G.ct.cur if x < 0]; hide(G.cb.root, True); G.ct.spin(.0+.25*(t-a)); shot(t, a, b, [0, 0, 1.0, -74, 9, 2.6, 36], [0, 0, 1.0, -62, 9, 2.4, 36]); r = G.ct.ring; label(t, 'X-ray tube', wpos(r, (-.14, 0, .5)), -260, -100, wt('tube', a)-.2, b); label(t, 'Detectors', wpos(r, (-.12, 0, -.43)), -330, 80, wt('detectors', a)-.1, b)
@sh(300.05)
def a(t, a, b): ct(t, lerp(-.75, .55, lin(t, a, b)), g=True); G.ct.spin(t*4.2); shot(t, a, b, [0, 0, .98, -44, 16, 3.4, 36], [0, 0, .98, -26, 11, 2.7, 36]); card(t, 'Hundreds', 'of views', 'from every direction', wt('hundreds', a), b)
@sh(306.95)
def a(t, a, b):
    ct3(t, (t-a)*.55-.5, 0); k = sm(t, a, a+2.4)
    for i, (n, v) in enumerate(G.mi.items()): hide(v, k < i/len(G.mi)*.95); hide(G.cgC, True); hide(G.cgB, True)
    hide(G.msh, k < .97); shot(t, a, b, [0, 0, 0, -20, 26, 1.35, 36], [0, 0, 0, -6, 24, 1.2, 36]); tag(t, '3D MODEL', wt('3', a)-.2, b)
@sh(311.35)
def a(t, a, b): ct3(t, .5+(t-a)*1.1, .25*math.sin((t-a)*1.2)); z = sm(t, wt('zoom', a), b); shot(t, a, b, [.02*z, 0, 0, -10, 22, 1.25, 36], [.02, 0, 0, -10, 22, 1.25, 36]); look(0, 0, .0, -10, 22, lerp(1.25, .72, z), 36)
@sh(315.0)
def a(t, a, b): k = sm(t, a+.2, a+1.9); ct3(t, -.35+.05*(t-a), 0, shell=t < a+.15, lift=k); hide(G.cgC, t < a+2.2); shot(t, a, b, [0, 0, .07, -16, 18, 1.45, 38], [.0, 0, .09, -10, 14, 1.35, 38])
@sh(318.6)
def a(t, a, b): ct3(t, .1+.15*(t-a), 0, shell=False, solo=('cheese', 'bottle')); hide(G.cgC, False); hide(G.cgB, t < a+.8); shot(t, a, b, [0, 0, .0, 28, 22, 1.2, 36], [0, 0, .0, 38, 18, 1.1, 36]); label(t, 'Size', wpos(G.mi['cheese'], (.0, 0, .012)), 220, -190, wt('size', a)-.1, wt('density', a)+1.6); label(t, 'Density', wpos(G.mi['bottle'], (0, 0, .012)), -260, -170, wt('density', a)-.1, b)
@sh(322.9)
def a(t, a, b): ct3(t, .9+.2*(t-a), 0, shell=True); on = t >= a+.333; hide(G.cgC, not on); hide(G.cgB, t < wt('liquids', a)-.2); shot(t, a, b, [0, 0, 0, -10, 28, 1.25, 36], [0, 0, 0, 4, 24, 1.1, 36]); tag(t, 'AUTOMATIC CHECK', a+.2, b)
@sh(326.7)
def a(t, a, b): use('open'); hide(G.ob.it['laptop'], False); hide(G.ob.it['book'], False); [hide(G.ob.it[n], True) for n in ('keys', 'cable')]; G.ob.open(1); shot(t, a, b, [0, .05, .03, 26, 38, 1.4, 34], [0, .03, .0, 14, 40, 1.15, 34]); label(t, 'Laptop: stays in', G.ob.it['laptop'].matrix_world @ Vector((.05, -.03, .01)), 330, -170, wt('laptop', a)-.1, b); label(t, 'Small liquids: stay in', G.ob.it['bottle'].matrix_world @ Vector((-.02, 0, .034)), -330, 265, wt('liquids', a)-.1, b)
@sh(332.75)
def a(t, a, b):
    use('us'); nl(); k = lin(t, a+.6, wt('296', a)+1.0) if 0 else lin(t, a+.4, b-2.2)
    for i, p in enumerate(G.pin): e = clamp(k*296-i); hide(p, e <= 0); p.location.z = .17+.5*(1-e)
    shot(t, a, b, [.4, .25, 0, -8, 52, 9.4, 40], [.4, .25, 0, 4, 60, 9.0, 40]); card(t, '1,162', 'CT scanners', 'at 296 airports, July 2026 (TSA)', wt('installed', a), b); note(t, 'Pins are illustrative', a+.6, b)
@sh(342.2)
def a(t, a, b): ct(t, lerp(-1.9, -1.45, sm(t, a, a+3)), cut=False); big(1.0); shot(t, a, b, [-1.15, 0, 1.0, -66, 13, 3.4, 36], [-1.1, 0, 1.0, -56, 12, 2.9, 36]); label(t, 'CT tunnel: smaller opening', (-1.09, -.33, 1.12), 330, -260, wt('smaller', a)-.2, b)
def big(k): G.cb.root.scale = (1, 1, 1)
@sh(346.6)
def a(t, a, b):
    ct(t, 9, cut=False); x = lerp(-2.3, -1.62, sm(t, a, a+1.4)); hide(G.cb.root, False); G.cb.root.scale = (1.5, 1.72, 2.1); G.cb.root.location = (x, 0, .95); shot(t, a, b, [-1.4, 0, 1.0, -48, 14, 3.4, 36], [-1.3, 0, 1.0, -58, 13, 3.0, 36]); label(t, 'Too big', (x, 0, 1.18), 260, -200, wt('longer', a)-.3, b)
@sh(349.85)
def a(t, a, b): row(t, 0); G.ro[0].root.location = (-2.5, -1, 0); hide(G.rn[0].root, False); G.rn[0].root.location = (3.5, -1, 0); [hide(x.root, True) for x in G.ro[1:]]; shot(t, a, b, [.6, -1, 1.2, -12, 12, 12.5, 38], [.6, -1, 1.2, 0, 11, 11.8, 38]); label(t, 'Old scanner', (-2.5, -1, 1.5), 0, -190, a+.3, b); label(t, 'CT: bigger, far more expensive', (3.5, -1.2, 1.75), 0, -160, wt('bigger', a)-.1, b)
def row(t, n):
    use('row')
    for i in range(3): G.ro[i].root.location = (0, i*2.9-1, 0); G.rn[i].root.location = (0, i*2.9-1, 0); hide(G.ro[i].root, i < n); hide(G.rn[i].root, i >= n)
@sh(356.75)
def a(t, a, b):
    n = 1+(t > a+1.4)+(t > a+2.9) if t > a+.3 else 0; n = min(n, 2); row(t, n); shot(t, a, b, [0, 1.7, .9, -38, 24, 9.6, 38], [0, 1.7, .9, -28, 22, 8.8, 38]); label(t, 'New', (0, -1.6, 1.75), -260, -90, a+.7, b)
def lane(): use('lane'); G.nb.at((-2.0, 3.9, .835)); G.l2.bagx(-2.0); G.p2.at((-3.1, 3.1, 0)); G.p2.pose('stand', look=-.5); G.p1.at((-2.08, -.6, 0), math.pi/2-.25).pose('reach', k=1.2); G.p1.grab((-1.9, -.2, .81), (-2.03, -.05, .82))
@sh(361.45)
def a(t, a, b): lane(); shot(t, a, b, [-1.6, 0, .95, 14, 22, 3.9, 36], [-1.65, 0, .95, 24, 22, 3.4, 36]); label(t, 'Laptop out', (-1.75, 0, .78), 330, 160, wt('laptop', a)-.2, b)
@sh(366.3)
def a(t, a, b): lane(); x = lerp(-2.0, -1.2, lin(t, a, b)); G.nb.at((x, 3.9, .835)); G.l2.bagx(x); G.p2.at((-3.1, 3.1, 0)); G.p2.pose('stand', look=-.5); shot(t, a, b, [-1.2, 3.9, 1.0, -30, 15, 4.0, 36], [-1.1, 3.9, 1.0, -22, 14, 3.5, 36]); label(t, 'Laptop in', (x, 3.8, .95), -180, -230, a+.3, b)
def bod(t, turn=True, scr=True):
    use('body'); hide(G.cap, False); hide(G.bof.root, False); hide(G.bbx, True); G.bper.pose('up'); s = .95*math.sin((t % 100)*1.5) if turn else 0
    for e in G.bp: e.rotation_euler.z = s
    for o in G.arc: hide(o, True)
    hide(G.bs, not scr); hide(G.bbx, True); hide(G.bph, True); G.bof.pose('stand'); return s
def bwaves(t, s, on=1):
    for i, o in enumerate(G.arc):
        q = i % 2; j = i//2; p = (t*1.1+(j % 3)/3) % 1; ang = s+q*math.pi; c = (.9*math.cos(ang), .9*math.sin(ang)); hide(o, not on); r = .08+.55*p; arc(o, c, r, ang+math.pi-.55, ang+math.pi+.55, 1.55 if j < 3 else .95)
@sh(368.6)
def a(t, a, b): bod(t, False); shot(t, a, b, [0, 0, 1.3, 34, 7, 6.6, 38], [0, 0, 1.3, 22, 6, 6.0, 38]); tag(t, 'NOW IT SCANS YOU', a+.2, b)
@sh(372.5)
def a(t, a, b): s = bod(t); bwaves(t, s); shot(t, a, b, [0, 0, 1.38, 12, 9, 5.7, 38], [0, 0, 1.38, -4, 7, 5.2, 38]); label(t, 'Millimeter waves', (.35, -.25, 1.55), 330, -190, wt('millimeter', a)-.2, b)
@sh(378.0)
def a(t, a, b):
    use('rad'); nl()
    for i, o in enumerate(G.ra):
        p = (t*.8+(i % 4)/4) % 1; c, ang = ((-1.7, 0), -.25) if i < 4 else ((.86, -.28), math.pi+.45); arc(o, c, .45+.75*p, ang-.5, ang+.5, 1.1 if i < 4 else .42)
    shot(t, a, b, [.25, 0, .85, -12, 15, 7.8, 38], [.35, 0, .85, 4, 13, 7.6, 38]); label(t, 'Some phones', (-1.7, -.05, 1.6), -120, -120, wt('phones', a)-.2, b); label(t, 'Car radar', (.9, -.3, .42), 100, 210, wt('car', a)-.1, b)
@sh(382.75)
def a(t, a, b): s = bod(t, scr=False); hide(G.cap, True); bwaves(t, s); shot(t, a, b, [0, 0, 1.25, -20, 44, 7.4, 38], [0, 0, 1.25, -8, 34, 6.8, 38]); label(t, 'Sweeping panels', (.95*math.cos(G.bp[0].rotation_euler.z), .95*math.sin(G.bp[0].rotation_euler.z), 1.9), 260, -60, a+.3, b)
@sh(387.6)
def a(t, a, b):
    bod(t, False, False); hide(G.bph, False); [hide(o, i > 3) for i, o in enumerate(G.arc)]
    for i, o in enumerate(G.arc[:4]): p = (t*1.3+i/4) % 1; arc(o, (.1, -.14), .05+.4*p, -.95, .0, .79)
    G.bp[0].rotation_euler.z = 1.35; G.bp[1].rotation_euler.z = 1.35; shot(t, a, b, [.08, -.05, .95, 70, 20, 2.3, 34], [.08, -.08, .88, 58, 22, 1.8, 34]); label(t, 'Phone in a pocket', (.099, -.141, .8), -330, 130, wt('phone', a)-.1, b)
@sh(392.4)
def a(t, a, b): bod(t, False); shot(t, a, b, [2.3, -1.3, 1.35, 96, 10, 2.4, 38], [2.2, -1.2, 1.4, 84, 8, 2.1, 38])
@sh(397.8)
def a(t, a, b): bod(t, False); hide(G.bof.root, True); on = t > wt('box', a)-.2; hide(G.bbx, not on); shot(t, a, b, [2.0, -1.0, 1.35, 44, 4, 1.75, 38], [2.0, -1.0, 1.35, 36, 3, 1.5, 38]); label(t, 'Same outline for everyone', (2.0+.17*.788, -1.0+.17*.616-.03, 1.12), 520, 190, wt('same', a)-.2, b); label(t, 'Look here', (2.0-.08*.788, -1.0-.08*.616-.02, 1.31), -330, 130, wt('spot', a)-.1, b)
@sh(404.2)
def a(t, a, b): mach(t, 0, False, False, beam=0); hide(G.mb.root, False); G.mb.at((-1.7+(t-a)*.2, 0, .835)); shot(t, a, b, [0, 0, .9, 26, 14, 5.4, 38], [0, 0, .9, 14, 13, 4.8, 38]); tag(t, 'ARE THEY SAFE?', a+.2, b)
@sh(407.6)
def a(t, a, b): mach(t, .1, True, False, gb=True, beam=1); G.m.bagx(9); shot(t, a, b, [0, 0, .98, -20, 8, 3.8, 38], [0, 0, .98, -8, 8, 3.4, 38]); label(t, 'Shielded box', (.5, -.4, 1.44), 260, -150, a+.3, b)
@sh(413.45)
def a(t, a, b):
    use('safe'); nl(); hide(G.sf, False); hide(G.fl, True); shot(t, a, b, [0, 0, .87, -14, 16, 3.1, 36], [0, 0, .87, 2, 14, 2.8, 36])
    for s, x, w, z in [('Food', -.55, 'food', .18), ('Medicine', 0, 'medicine', .26), ('Phone', .55, 'phone', .36)]: label(t, s, (x, 0, .737+z), 0, -130, wt(w, a)-.15, b)
@sh(416.75)
def a(t, a, b):
    use('safe'); nl(); hide(G.sf, True); hide(G.fl, False); k = sm(t, wt('fog', a)-1.6, wt('fog', a)+.3)
    for i, o in enumerate(G.fpx): paint(o, M('f0e3cf' if k > (i+1)/10 else 'a87a4a', .4))
    shot(t, a, b, [.1, 0, .88, -16, 12, 1.9, 36], [.12, 0, .88, -4, 10, 1.7, 36]); label(t, 'Undeveloped film', (-.3, -.1, 1.0), -160, -240, wt('undeveloped', a)-.1, b); label(t, 'Fogged', (.43, -.055, .9), 200, -220, wt('fog', a), b)
@sh(422.45)
def a(t, a, b): use('wave'); nl(); hide(G.w1, False); hide(G.w2, True); pp(1); G.pp.at((1.9, 0, 0), math.pi).pose(); wave(G.w1, -2.4, 1.75, 0, 1.2, 2.2, .16, t*4); paint(G.w1, M('5ad1ff', .5, emi=2)); hide(G.lamp, True); shot(t, a, b, [.2, 0, 1.05, -20, 7, 5.4, 38], [.6, 0, 1.05, -10, 6, 4.8, 38]); w = .16*math.sin(2*math.pi*.2/2.2-t*4); label(t, 'Weak radio waves', (.2, 0, 1.2+w), -100, -250+547*w, wt('radio', a)-.1, b)
