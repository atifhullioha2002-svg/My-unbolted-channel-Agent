from shots2 import *
@sh(156.95)
def a(t, a, b): mach(t, lerp(-.5, -.2, lin(t, a, b)), gb=True, beam=1); G.m.bagx(9); shot(t, a, b, [0, .05, .95, -18, 14, 2.6, 36], [0, .05, .95, -6, 13, 2.3, 36]); tag(t, 'NOT ONE PICTURE', a+.1, b)
@sh(159.45)
def a(t, a, b):
    use('slice'); nl(); k = lin(t, a-.3, wt('hundreds', a)+1.6); slices(t, k); shot(t, a, b, [-.5, 0, 1.5, -30, 8, 5.4, 40], [.1, 0, 1.5, -16, 6, 5.2, 40]); label(t, 'One thin slice', ((k-.5)*G.slW+.02, -.03, 2.1), 330, 60, wt('slice', a), wt('hundreds', a))
@sh(167.1)
def a(t, a, b): use('desk'); hide(G.ds.root, False); G.ds.pose('sit'); G.ds.root.location.z = 0; G.ds.pose('sit'); [hide(o, True) for o in G.rb]; shot(t, a, b, [0, 0, 1.1, -26, 14, 2.6, 38], [-.1, .1, 1.12, -14, 12, 1.9, 38])
@sh(171.55)
def a(t, a, b): use('desk'); hide(G.ds.root, True); [hide(o, True) for o in G.rb]; shot(t, a, b, [0, .1, 1.12, -6, 14, 1.75, 42], [0, .1, 1.12, 6, 12, 1.62, 42]); label(t, 'View from above', (-.36, .1, 1.29), -200, -150, wt('two', a)+.3, b); label(t, 'View from the side', (.36, .1, 1.29), 200, -150, wt('angles', a), b)
@sh(177.0)
def a(t, a, b): use('pic'); nl(); G.wipe(0); shot(t, a, b, [0, 0, .1, -14, 4, 4.8, 42], [0, 0, .1, -4, 3, 4.2, 42]); tag(t, 'HOW IT READS MATERIAL', a+.1, b)
@sh(181.65)
def a(t, a, b): use('pair'); nl(); shot(t, a, b, [0, .6, 1.75, -14, 8, 8.0, 38], [0, .6, 1.8, 2, 7, 7.4, 38]); label(t, 'Pile of clothes', (-1.05, -.4, 1.3), -410, 60, wt('clothes', a)-.2, wt('look', a)); label(t, 'Thin metal', (1.05, -.4, .92), 300, 60, wt('metal', a), wt('look', a)); label(t, 'Same shadow', (-.6, 1.55, 2.5), 330, -260, wt('look', a)+.1, b)
@sh(188.1)
def a(t, a, b): dual(t, None, 3, 3, sm(t, a, a+2)); shot(t, a, b, [-.4, 0, 1.35, -26, 8, 6.4, 38], [0, 0, 1.35, -14, 7, 6.0, 38]); label(t, 'High energy', (.4, -.45, 1.86), 260, -190, wt('high', a), b); label(t, 'Low energy', (.4, -.45, 1.0), 260, 190, wt('low', a), b)
@sh(193.0)
def a(t, a, b): dual(t, None, 3, 3); shot(t, a, b, [0, 0, 1.4, 22, 14, 6.6, 38], [0, 0, 1.4, 32, 13, 6.0, 38]); card(t, 'Dual energy', 'X-ray', '', a+.1, b)
@sh(198.2)
def a(t, a, b): dual(t, 'light', 3, 1); shot(t, a, b, [0, 0, 1.35, -30, 9, 6.2, 38], [.2, 0, 1.35, -14, 8, 5.6, 38]); label(t, 'Light elements', (0, -.75, 2.1), 100, -120, a+.2, wt('block', a)); label(t, 'Low energy blocked', (-.2, -.45, .85), -330, 170, wt('low', a)-.2, b); label(t, 'High energy passes', (1.6, -.45, 1.82), 60, -190, wt('high', a)-.4, b)
@sh(206.0)
def a(t, a, b): dual(t, 'heavy', 0, 0); shot(t, a, b, [0, 0, 1.35, 16, 9, 5.8, 38], [0, 0, 1.35, 6, 8, 5.4, 38]); label(t, 'Iron and steel', (.1, -.75, 2.1), 240, -100, a+.2, b); label(t, 'Both blocked', (-.3, -.45, 1.4), -330, 200, wt('both', a)-.2, b)
def b_two():
    with world('two'):
        navy('tw'); G.t1 = screen((-1.0, 0, 1.5), 1.8, 'x_top_high.jpg'); G.t2 = screen((1.0, 0, 1.5), 1.8, 'x_top_low.jpg'); G.t3 = screen((0, -.4, 1.5), 2.6, 'x_top.jpg')
        for x in (-1, 1): box((x, .06, .5), (.1, .08, 1), '33486f', .01); box((x, .1, .03), (.8, .5, .05), '33486f', .01)
BUILD['two'] = b_two
@sh(210.55)
def a(t, a, b): use('two'); nl(); hide(G.t3, True); G.t1.location.x = -1.0; G.t2.location.x = 1.0; shot(t, a, b, [0, 0, 1.45, -12, 5, 5.7, 40], [0, 0, 1.45, 4, 5, 5.2, 40]); label(t, 'High energy', (-1.0, 0, 1.95), 0, -110, a+.2, b); label(t, 'Low energy', (1.0, 0, 1.95), 0, -110, a+.5, b)
@sh(217.0)
def a(t, a, b): use('pic'); nl(); G.wipe(lin(t, a+.1, b-.2)); look(0, 0, .1, lerp(4, -3, lin(t, a, b)), 2, 4.0, 42)
@sh(219.0)
def a(t, a, b): tab(t, ('chz', 'pnb', 'cho'), 0); G.tb['chz'].location.x = -.75; G.tb['pnb'].location.x = 0; G.tb['cho'].location.x = .75; [tab(t, ('chz', 'pnb', 'cho'), 1) for _ in [0] if t > wt('organic', a)-.1]; shot(t, a, b, [0, 0, .85, -18, 20, 3.7, 36], [0, 0, .85, -4, 17, 3.3, 36]); tag(t, 'ORANGE = ORGANIC', wt('organic', a)-.2, b)
@sh(225.7)
def a(t, a, b):
    tab(t, ('can',)); [paint(o, M('6fd98a', .45) if t > a+.7 else M('c3cad1', .25, .8)) for o in G.can]; shot(t, a, b, [.57, 0, .87, -24, 14, 1.7, 36], [.57, 0, .87, -8, 12, 1.5, 36]); tag(t, 'GREEN = MIXED, LIGHT METALS', a+.2, b); label(t, 'Aluminum', (.57, -.066, .9), 250, -270, wt('aluminum', a)-.2, b)
@sh(231.4)
def a(t, a, b):
    tab(t, ('fst',)); [paint(c, M('3f82f0', .4) if t > a+.7 else M('b9c3cd', .25, .9)) for e in G.fst for c in e.children]; shot(t, a, b, [0, 0, .92, 14, 16, 2.3, 36], [0, 0, .92, 0, 14, 2.0, 36]); tag(t, 'BLUE = HEAVY METALS', a+.2, b); label(t, 'Steel', (.5, -.06, 1.05), 230, -130, wt('steel', a), b)
@sh(235.15)
def a(t, a, b): use('pic'); nl(); G.wipe(1.1); shot(t, a, b, [.4, 0, .5, 4, 0, 2.8, 42], [.9, 0, .72, 0, 0, 1.2, 42]); label(t, 'Keys', (.93, -.01, .72), -230, 150, wt('keys', a)-.15, b)
def scrn(i):
    for j, o in enumerate(G.tx): hide(o, j != i)
@sh(239.05)
def a(t, a, b):
    use('insp'); scrn(0); G.io.pose('stand', look=0); G.ip.pose(look=.2*math.sin(t)); hide(G.sw, True); [hide(p, True) for p in G.pt]; G.io.at((-.33, .7, 0), -math.pi/2).pose('reach', k=.5); G.ib.at((-.35, .05, 1.0)); G.io.grab((-.54, .2, 1.1), (-.16, .2, 1.1)); shot(t, a, b, [-.2, 0, 1.15, 34, 14, 4.6, 38], [-.2, 0, 1.2, 22, 12, 3.8, 38]); tag(t, 'WHY BAGS GET CHECKED', a+.2, b)
def tb0(): 
    for n, x in [('blk', -1.2), ('chz', -.4), ('pnb', .4), ('cho', 1.2)]: G.tb[n].location.x = x
@sh(246.15)
def a(t, a, b): tab(t, ('blk',)); G.tb['blk'].location.x = 0; tab(t, ('blk',), t > wt('organic', a)); shot(t, a, b, [0, 0, .83, -30, 16, 1.7, 36], [0, 0, .83, -14, 14, 1.4, 36]); label(t, 'Explosive block (generic)', (.05, -.1, .9), 320, -190, a+.4, b)
@sh(251.75)
def a(t, a, b):
    tab(t, ('blk', 'chz', 'pnb', 'cho')); tb0(); shot(t, a, b, [0, 0, .85, -22, 18, 5.2, 36], [0, 0, .85, -6, 16, 4.8, 36])
    for n, s, w in [('chz', 'Cheese', 'cheese'), ('pnb', 'Peanut butter', 'peanut'), ('cho', 'Chocolate', 'chocolate')]: label(t, s, G.tb[n].location+Vector((0, 0, .08 if n == 'cho' else .2)), 0, -190, wt(w, a)-.1, b)
@sh(260.65)
def a(t, a, b): tab(t, ('blk', 'chz', 'pnb', 'cho'), 1); tb0(); shot(t, a, b, [0, 0, .85, -8, 16, 5.0, 36], [0, 0, .85, 8, 20, 4.7, 36]); card(t, 'Same shade', 'of orange', 'similar density, similar atoms', a+.3, b)
@sh(264.8)
def a(t, a, b): use('desk'); hide(G.ds.root, False); G.ds.pose('sit'); on = t > a+.5 and int(t*4) % 2 == 0 or t > a+2; [hide(o, not on) for o in G.rb]; shot(t, a, b, [-.3, .1, 1.15, -10, 10, 1.0, 40], [-.29, .1, 1.17, -2, 6, .72, 40]); label(t, 'Flagged', (-.341, .098, 1.2), -230, 190, a+.7, b)
@sh(267.55)
def a(t, a, b): use('desk'); hide(G.ds.root, False); G.ds.pose('sit', look=.12*math.sin(t)); [hide(o, True) for o in G.rb]; shot(t, a, b, [.1, -.3, 1.17, 114, 9, 2.1, 38], [.1, -.32, 1.17, 104, 9, 1.85, 38])
def swab(t, close=0):
    use('insp'); scrn(0); [hide(p, True) for p in G.pt]; ph = t*5; G.io.pose('wipe', ph); hide(G.sw, False); G.io.at((-.34, .6, 0), -math.pi/2); G.io.pose('reach', k=.5); G.ip.pose(); hx, hy = -.2+.07*math.sin(ph), .07+.03*math.cos(ph*.5); G.ib.at((-.3, .0, 1.0)); G.io.grab((-.5, .17, 1.11), (hx, hy, 1.14)); G.sw.location = (hx, hy-.02, 1.118)
@sh(269.6)
def a(t, a, b): swab(t); shot(t, a, b, [-.15, .15, 1.15, 26, 20, 2.5, 38], [-.15, .1, 1.12, 14, 24, 1.7, 38]); label(t, 'Test cloth', G.sw.location, 330, 120, wt('small', a)-.2, b)
@sh(274.05)
def a(t, a, b):
    use('insp'); scrn(0 if t < 275.8 else 1 if t < 279.3 else 2); G.ib.at((-.35, 0, 1.0)); G.io.pose('reach', k=.5); G.io.at((.4, .8, 0)); hide(G.sw, False); G.sw.location = (.75, -.13, .965); [hide(p, True) for p in G.pt]
    for i, p in enumerate(G.pt): q = (t*.6+i*.137) % 1; hide(p, t < wt('tiny', a)-.4); p.location = (.75+.05*math.sin(i*2.4)*(1+q), -.17-.02*math.cos(i), .985+q*.16)
    shot(t, a, b, [.75, 0, 1.05, -26, 16, 1.7, 36], [.75, -.05, 1.03, -14, 14, 1.1, 36]); label(t, 'Tiny chemical traces', (.75, -.17, 1.0), -420, 150, wt('tiny', a), b)
def lerpv(a, b, k): return Vector(a).lerp(Vector(b), k)
