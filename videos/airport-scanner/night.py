"""Night scenes made real: airliner with proper skin, moonlit cloud sea, wet runway, the town with scanned stone, slate and asphalt, candles that glow."""
from worlds3 import *
from stage import pbr, scan
import bmesh as _b
import stage, kit
from real import _n1, _mats, ENV, BG2, GLOSS
from real import noise, decal, quad
NENV = bpy.data.images.load(HERE+'/assets_ph/hdri/qwantani_night_puresky.hdr', check_existing=True)
NIGHT = {'town', 'rwy', 'mem'}
def _sky(R=3000):
    """real star sky, seen only by the camera"""
    m = bpy.data.materials.get('nsky')
    if not m:
        m = bpy.data.materials.new('nsky'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); L = t.links.new; g = _n1(t, 'NewGeometry'); n = _n1(t, 'VectorMath', operation='SCALE'); n.inputs[3].default_value = -1; L(g.outputs['Incoming'], n.inputs[0]); e = _n1(t, 'TexEnvironment'); e.image = bpy.data.images.load(HERE+'/assets_ph/hdri/qwantani_night_puresky.hdr', check_existing=True); L(n.outputs[0], e.inputs[0])
        gm = _n1(t, 'Gamma'); gm.inputs[1].default_value = 1.15; L(e.outputs[0], gm.inputs[0]); bw = _n1(t, 'RGBToBW'); L(gm.outputs[0], bw.inputs[0]); tn = _n1(t, 'Mix', data_type='RGBA', blend_type='MULTIPLY'); tn.inputs['Factor'].default_value = 1; L(bw.outputs[0], tn.inputs['A']); tn.inputs['B'].default_value = (.5, .72, 1.25, 1); em = _n1(t, 'Emission'); em.inputs[1].default_value = .15; L(tn.outputs['Result'], em.inputs[0]); o = _n1(t, 'OutputMaterial'); L(em.outputs[0], o.inputs[0])
    o = noshadow(ob(mesh('nsk', lambda bm: _b.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=R)), m)); [setattr(o, k, False) for k in ('visible_diffuse', 'visible_glossy', 'visible_transmission', 'visible_volume_scatter')]; return o
_nl0 = nightl
def nightl(k=1.):
    light(d=(-.45, -.35, .8), e=.75*k, col='a9c2ea', amb=.05*k, sky=('10151f', '0a0e17', '05070c')); sc.view_settings.exposure = .25; SUN.data.angle = math.radians(2); ENV.image = NENV; BG2.inputs[1].default_value = .1*k
def grid(n, s, f=None):
    def g(bm):
        _b.ops.create_grid(bm, x_segments=n, y_segments=n, size=s)
        if f:
            for v_ in bm.verts: v_.co.z = f(v_.co.x, v_.co.y)
    return g
_bk = {}
def bake(key, make):
    """build something from many parts once, melt it into one mesh; every later copy is a cheap duplicate"""
    if key not in _bk:
        c = bpy.data.collections.new('tmp'); kit._cur.append(c); sc.collection.children.link(c); e = make(); kit._cur.pop(); bpy.context.view_layer.update(); I = e.matrix_world.inverted(); bm = _b.new(); mats = []
        dg = bpy.context.evaluated_depsgraph_get()
        for o in [o for o in e.children_recursive if o.type in ('MESH', 'CURVE')]:
            ev = o.evaluated_get(dg); me = bpy.data.meshes.new_from_object(ev); mt = o.material_slots[0].material if o.material_slots else None
            mp = [sl.material for sl in o.material_slots] or [None]; ix = []
            for q in mp:
                if q not in mats: mats.append(q)
                ix.append(mats.index(q))
            me.transform(I@o.matrix_world)
            if (I@o.matrix_world).determinant() < 0: me.flip_normals()
            for p_ in me.polygons: p_.material_index = ix[min(p_.material_index, len(ix)-1)]
            bm.from_mesh(me); bpy.data.meshes.remove(me)
        out = bpy.data.meshes.new('bk'); bm.to_mesh(out); bm.free(); [out.materials.append(q) for q in mats]
        for o in list(e.children_recursive)+[e]: bpy.data.objects.remove(o)
        sc.collection.children.unlink(c); bpy.data.collections.remove(c); _bk[key] = out
    return _bk[key]
def thin(key, make, n):
    """far-away prop: same shape with about n faces"""
    if ('thin', key) not in _bk:
        me = bake(key, make); print('thin', key, len(me.polygons)); o = bpy.data.objects.new('t', me); sc.collection.objects.link(o)
        if len(me.polygons) > n: q = o.modifiers.new('d', 'DECIMATE'); q.ratio = n/len(me.polygons)
        _bk['thin', key] = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    return _bk['thin', key]
def put(key, make, p, rz=0, s=1., parent=None, n=0): o = link(bpy.data.objects.new('bk', thin(key, make, n) if n else bake(key, make)), parent); o.location = p; o.rotation_euler.z = rz; o.scale = (s,)*3; return o
def lamp_(p, e=60, col='ffb367', r=.25, d=22):
    l = bpy.data.lights.new('l', 'POINT'); l.energy = e; l.color = srgb(col); l.shadow_soft_size = r; l.use_shadow = False; l.use_custom_distance = True; l.cutoff_distance = d; o = bpy.data.objects.new('l', l); o.location = p; return link(o)
# ---------------------------------------------------------------- airliner, 38 m, nose to +x
def _hull():
    """fuselage skin: gloss white, belly grey, fine frame joints"""
    if 'hull' in _mats: return _mats['hull']
    m = bpy.data.materials.new('hull'); m.use_nodes = True; t = m.node_tree; p = t.nodes['Principled BSDF']; L = t.links.new; tc = _n1(t, 'TexCoord'); s = _n1(t, 'SeparateXYZ'); L(tc.outputs['Object'], s.inputs[0]); r = _n1(t, 'ValToRGB'); mr = _n1(t, 'MapRange'); mr.inputs['From Min'].default_value = -2; mr.inputs['From Max'].default_value = 2; L(s.outputs[0], mr.inputs[0]); L(mr.outputs[0], r.inputs[0]); e = r.color_ramp
    e.elements[0].position = .36; e.elements[0].color = (.6, .62, .64, 1); e.elements[1].position = .37; e.elements[1].color = (.6, .62, .64, 1)                                              # object x runs top to bottom of the lathe (it is turned on its side)
    n = _n1(t, 'TexNoise'); n.inputs['Scale'].default_value = .9; n.inputs['Detail'].default_value = 5; L(tc.outputs['Object'], n.inputs['Vector']); q = _n1(t, 'MapRange'); q.inputs['To Min'].default_value = .2; q.inputs['To Max'].default_value = .42; L(n.outputs[0], q.inputs[0]); L(q.outputs[0], p.inputs['Roughness'])
    w = _n1(t, 'Math', operation='PINGPONG'); w.inputs[1].default_value = .8; L(s.outputs[2], w.inputs[0]); c = _n1(t, 'Math', operation='LESS_THAN'); c.inputs[1].default_value = .012; L(w.outputs[0], c.inputs[0]); mx = _n1(t, 'Mix', data_type='RGBA'); L(c.outputs[0], mx.inputs['Factor']); L(r.outputs[0], mx.inputs['A']); mx.inputs['B'].default_value = (.34, .36, .38, 1); L(mx.outputs['Result'], p.inputs['Base Color'])
    p.inputs['Coat Weight'].default_value = .4; p.inputs['Coat Roughness'].default_value = .1; _mats['hull'] = m; return m
def foil(secs, mt, parent, n=14):
    """lofted wing: each section = (x of leading edge, y, z, chord, thickness, vertical?)"""
    P = [(.5*(1-math.cos(math.pi*i/n))) for i in range(n+1)]; th = lambda u: 5*(.2969*math.sqrt(u)-.126*u-.3516*u*u+.2843*u**3-.1036*u**4)
    def f(bm):
        R_ = []
        for x, y, z, c, t_, v in secs:
            row = [(x-u*c, th(u)*t_*c) for u in P]+[(x-u*c, -th(u)*t_*c) for u in P[-2:0:-1]]; R_.append([bm.verts.new((a, y+(q if v else 0), z+(0 if v else q))) for a, q in row])
        for a, b in zip(R_, R_[1:]):
            for i in range(len(a)): bm.faces.new([a[i], a[(i+1) % len(a)], b[(i+1) % len(a)], b[i]])
        bm.faces.new(R_[0]); bm.faces.new(R_[-1]); _b.ops.recalc_face_normals(bm, faces=bm.faces)
    me = mesh(('foil', str(secs)), f); me.set_sharp_from_angle(angle=math.radians(40)); return ob(me, mt, parent=parent)
def plane(p, s=1., parent=None, livery='1f3550', body=None, nose=True, gear=False):
    e = empty(p, parent); e.scale = (s,)*3; H_ = _hull(); lv = M(livery, .28); wg = M('b4babf', .34, .3); al = M('c2c6ca', .22, .95); ax = (0, math.pi/2, 0); g = GLOSS('0a0d12')
    pr = [(2*max(0, 1-((z-12.6)/6.6)**2)**.56 if z > 12.6 else 2. if z > -8 else 2*(1-((-8-z)/11.4)**1.75*.93), z) for z in [19.2, 19.17, 19.1, 18.95, 18.7, 18.3, 17.8, 17.2, 16.4, 15.4, 14.2, 12.6, 9, 5, 0, -4, -8, -9.5, -11, -12.5, -14, -15.5, -17, -18.3, -19.3]]; pr[-1] = (0, -19.4)
    f = ob(mesh('fus', lambda bm: None), H_, parent=e) if False else lathe(pr, H_, rot=ax, parent=e, n=72)
    for q in (-1, 1):
        foil([(5.2, q*1.2, -1.05, 7.4, .13, 0), (2.2, q*6, -.6, 5.0, .115, 0), (-3.9, q*17.2, .55, 1.75, .1, 0), (-4.5, q*17.7, 1.0, 1.35, .09, 0), (-5.2, q*17.95, 2.3, .8, .08, 0)], wg, e); foil([(-13.6, q*.5, .75, 4.0, .1, 0), (-16.8, q*6.6, 1.35, 1.7, .09, 0)], wg, e)
        x0, y0, z0 = 4.4, q*5.7, -2.05; lathe([(.82, -1.9), (1.02, -1.0), (1.14, .2), (1.13, 1.3), (1.05, 1.72), (.98, 1.78), (.93, 1.7), (.95, 1.2), (.96, .6)], lv, (x0, y0, z0), ax, e, 48); lathe([(1.06, 1.68), (1.0, 1.8), (.93, 1.7), (.94, 1.45)], al, (x0+.01, y0, z0), ax, e, 48); lathe([(0, .55), (.96, .55)], M('111317', .6), (x0, y0, z0), ax, e, 40); lathe([(.24, .6), (.18, .85), (0, 1.02)], M('5b6066', .3, .8), (x0, y0, z0), ax, e, 24)
        for i in range(22): a = i*2*math.pi/22; b_ = box((x0+.62, y0+.58*math.cos(a), z0+.58*math.sin(a)), (.05, .72, .13), M('3b3f45', .35, .8), .01, (a, 0, 0), e)
        lathe([(.62, -2.9), (.7, -1.9), (.6, -1.8)], M('6b6259', .4, .9), (x0, y0, z0), ax, e, 32); lathe([(0, -3.5), (.3, -2.8), (.34, -1.9)], M('54504b', .4, .9), (x0, y0, z0), ax, e, 24); foil([(x0+.9, y0, z0+.95, 4.4, .07, 0), (x0-.2, y0, z0+1.45, 3.4, .07, 0)], wg, e) if 0 else box((x0-1.1, y0, z0+1.2), (3.2, .22, .7), wg, .1, parent=e)
        for i in range(40): box((11.6-i*.53, q*1.955, .52), (.2, .06, .31), g, .06, parent=e, seg=3)
        rx = lambda x: 2*max(0, 1-((x-12.6)/6.6)**2)**.56                                  # cockpit glass follows the nose: three panes a side, corners as (x, degrees from the top)
        for A_, B_, C_, D_ in (((17.98, 3), (17.72, 35), (16.98, 31), (17.2, 3)), ((17.66, 39), (17.2, 63), (16.56, 55), (16.92, 34)), ((17.12, 67), (16.5, 83), (16.05, 73), (16.48, 59))):
            for gr_, mt_, up_ in ((.0, g, 1.012), (.10, M('3a4048', .5), 1.006)):
                R_ = []
                for j in range(9):
                    v_ = -gr_+(1+2*gr_)*j/8; row = []
                    for i in range(9): u = -gr_*.7+(1+1.4*gr_)*i/8; p0 = [lerp(A_[n_], B_[n_], u) for n_ in (0, 1)]; p1 = [lerp(D_[n_], C_[n_], u) for n_ in (0, 1)]; x_ = lerp(p0[0], p1[0], v_); f_ = math.radians(max(.6, lerp(p0[1], p1[1], v_))); row.append((x_, q*rx(x_)*up_*math.sin(f_), rx(x_)*up_*math.cos(f_)))
                    R_.append(row)
                quad(R_, mt_, e)
        rb = lambda x: rx(x) if x > 12.6 else 2. if x > -8 else 2*(1-((-8-x)/11.4)**1.75*.93)
        for x_ in (13.35, -10.35):                                                          # doors lie in the skin: a thin dark joint, then the door itself, and its small window
            for hw, a0, a1, up_, mt_ in ((.50, 62, 119, 1.0012, M('6b7076', .5)), (.475, 63.2, 117.8, 1.0022, M('dfe1e3', .3)), (.1, 72, 82, 1.0032, g)):
                quad([[(x_+q*-hw+q*2*hw*i/6, q*rb(x_+q*-hw+q*2*hw*i/6)*up_*math.sin(math.radians(f_)), rb(x_+q*-hw+q*2*hw*i/6)*up_*math.cos(math.radians(f_))) for i in range(7)] for f_ in [a1+(a0-a1)*k_/12 for k_ in range(13)]], mt_, e)
    foil([(-10.4, 0, 1.55, 6.6, .09, 1), (-13.2, 0, 3.2, 4.9, .085, 1), (-17.2, 0, 8.3, 2.3, .08, 1)], lv, e); lathe([(0, -5.5), (.9, -4.8), (1.5, -3), (1.55, 1.5), (1.0, 4.5), (0, 5.4)], H_, (.6, 0, -1.02), ax, e, 40, (.8, 1.25, 1))
    if gear:
        r = M('15161a', .8); st = M('9aa0a6', .3, .9)
        for x_, y_, w_, n_ in ((13.2, 0, .34, 1), (-.6, -2.6, .52, 2), (-.6, 2.6, .52, 2)):
            cyl((x_, y_, (-1.6-4+w_)/2), .09, 4-w_-1.6, st, parent=e, n=16)
            for j in range(n_):
                for q in (-1, 1): u = x_+(j*2-n_+1)*.58; cyl((u, y_+q*.27, -4+w_), w_, .3, r, (math.pi/2, 0, 0), e, bev=.07); cyl((u, y_+q*.27, -4+w_), w_*.45, .32, st, (math.pi/2, 0, 0), e)
    return e
def brand(e):
    """the channel's own airline: UNBOLTED along the cabin, the three nuts on the tail"""
    for q in (-1, 1):
        L_ = 8.0; a0, a1 = math.radians(24), math.radians(52); x0 = 7.3
        quad([[(x0+(-q)*(-L_/2+L_*i/8)*1., q*2.012*math.cos(a), 2.012*math.sin(a)) for i in range(9)] for a in [a0+(a1-a0)*j/8 for j in range(9)]], decal('logo_word.png'), e)
        zc, w = 4.75, 1.5; tl = math.atan2(2.7, 5.1); ct, st = math.cos(tl), math.sin(tl); xc = -15.65-(zc-3.2)*2.7/5.1                # middle of the fin; the mark leans back with it
        quad([[(xc+u*ct-v_*st, q*(.225-.012*(v_*ct+u*st)), zc+v_*ct+u*st) for u in ((-w, w) if q < 0 else (w, -w))] for v_ in (-w, w)], decal('logo.png', .35), e)
def lights_(e):
    w = M('ffd9a0', .5, emi=3.4)
    for q in (-1, 1):
        for i in range(40):
            if (i*7+q) % 9: noshadow(box((11.6-i*.53, q*1.975, .52), (.17, .05, .27), w, .05, parent=e))
        noshadow(ball((-4.6, q*17.95, 1.2), .11, M('ff2a1f' if q > 0 else '35e07a', .5, emi=30), e, n=8))
    noshadow(ball((-.5, 0, 2.08), .12, M('ff2a1f', .5, emi=30), e, n=8)); noshadow(ball((-19.4, 0, .1), .1, M('ffffff', .5, emi=30), e, n=8))
# ---------------------------------------------------------------- moonlit sea of clouds under the plane
def clouds(z, S=2600, n=420):
    N_ = noise
    def h(x, y):
        P = Vector((x*.0017, y*.0024, 3.)); w_ = N_.noise(P*.45+Vector((5, 1, 0))); a = sum(abs(N_.noise(P*2**k_+Vector((k_*3.7, 0, w_*.6))))*.52**k_ for k_ in range(5)); return 135*a*(.7+.6*max(0, w_+.45))
    m = bpy.data.materials.new('cloud'); m.use_nodes = True; t = m.node_tree; L = t.links.new; t.nodes.clear(); d = _n1(t, 'BsdfDiffuse'); d.inputs[0].default_value = (.62, .66, .74, 1); g = _n1(t, 'NewGeometry'); ns = _n1(t, 'TexNoise'); ns.inputs['Scale'].default_value = .035; ns.inputs['Detail'].default_value = 8; ns.inputs['Roughness'].default_value = .6; L(g.outputs['Position'], ns.inputs['Vector']); bu = _n1(t, 'Bump'); bu.inputs['Strength'].default_value = .3; bu.inputs['Distance'].default_value = 7; L(ns.outputs[0], bu.inputs['Height']); L(bu.outputs[0], d.inputs['Normal'])
    cd_ = _n1(t, 'CameraData'); mr = _n1(t, 'MapRange', interpolation_type='SMOOTHSTEP'); mr.inputs['From Min'].default_value = 500; mr.inputs['From Max'].default_value = 2300; L(cd_.outputs['View Distance'], mr.inputs[0]); em = _n1(t, 'Emission'); em.inputs[0].default_value = (.012, .02, .04, 1); em.inputs[1].default_value = 1; mx = _n1(t, 'MixShader'); L(mr.outputs[0], mx.inputs[0]); L(d.outputs[0], mx.inputs[1]); L(em.outputs[0], mx.inputs[2]); o = _n1(t, 'OutputMaterial'); L(mx.outputs[0], o.inputs[0])
    return noshadow(ob(mesh('cldm', grid(n, S, h)), m, (0, 0, z)))
def b_town():
    with world('air'):
        G.tj = plane((0, 0, 1500), 1.6, livery='0b1220'); brand(G.tj); lights_(G.tj); clouds(1130); _sky(3400).location.z = 1500
    with world('town'):
        _sky(3400); rnd = random.Random(5); gr = pbr('sparse_grass', 5., '3c4a30', dark=.55); asp = pbr('asphalt_02', 5., rough=.75); pav = pbr('concrete_floor_01', 2.5, dark=.7); wl = [pbr('grey_plaster', 3.), pbr('painted_plaster_wall', 3.), pbr('brick_wall_006', 2.4), pbr('beige_wall_001', 3.)]; rf = [pbr('grey_roof_tiles_02', 2.2, dark=.8), pbr('clay_roof_tiles_02', 2.4, dark=.6)]
        hill = lambda x, y: max(0, (math.hypot(x*.8, y)-260)/900)**1.35*420*(1+.5*noise.fractal(Vector((x*.0016, y*.0016, 2)), 1, 2, 4))
        ob(mesh('tg', grid(160, 1600, hill)), gr).visible_shadow = False; wn = M('ffc27a', .5, emi=2.6); fr = M('d8d2c6', .6); G.ts = []; w0 = M('0c1016', .15)
        def house(w, d, h, W_, R_):
            e = empty((0, 0, 0)); gb = 2.9
            def body(bm):
                a = [bm.verts.new((sx*w/2, sy*d/2, z_)) for z_ in (-.3, h) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; t1, t2 = bm.verts.new((-w/2, 0, h+gb)), bm.verts.new((w/2, 0, h+gb))
                for i in range(4): bm.faces.new([a[i], a[(i+1) % 4], a[4+(i+1) % 4], a[4+i]])
                bm.faces.new([a[5], a[6], t2]); bm.faces.new([a[7], a[4], t1]); _b.ops.recalc_face_normals(bm, faces=bm.faces)
            ob(mesh(('hs', w, d, h), body, False), W_, parent=e)
            for q in (-1, 1):
                L_ = math.hypot(d/2+.35, gb+.0); a_ = math.atan2(gb, d/2); o = box((0, q*(d/4+.12), h+gb/2-.02), (w+.4, math.hypot(d/2, gb)+.45, .14), R_, .02, (-q*a_, 0, 0), e); box((0, q*(d/2+.32), h-.12), (w+.4, .12, .1), M('2b2d30', .5), .03, parent=e)
            for q in (-1, 1): box((q*(w/2-.55), 0, h+gb+.45), (.75, 1.1, 1.5), wl[2], .03, parent=e); [cyl((q*(w/2-.55), y_, h+gb+1.35), .12, .4, M('8a5a42', .8), parent=e, n=12) for y_ in (-.3, .3)]
            for sy in (-1, 1):
                for z_ in (1.45, 4.1):
                    for x_ in (-w*.32, 0, w*.32):
                        if z_ < 2 and x_ == 0: box((0, sy*(d/2+.02), 1.05), (.98, .08, 2.1), M(rnd.choice(['3a1f1c', '1f2f28', '23283a']), .4), .02, parent=e); box((0, sy*(d/2+.06), .02), (1.4, .7, .18), pav, .02, parent=e); continue
                        on = rnd.random() < .36; box((x_, sy*(d/2+.005), z_), (1.12, .1, 1.26), fr, .015, parent=e); o = box((x_, sy*(d/2+.045), z_), (.96, .05, 1.1), wn if on else w0, 0, parent=e); noshadow(o); box((x_, sy*(d/2+.075), z_), (.05, .03, 1.1), fr, 0, parent=e); box((x_, sy*(d/2+.075), z_), (.96, .03, .05), fr, 0, parent=e); box((x_, sy*(d/2+.08), z_-.7), (1.3, .2, .09), pav, .01, parent=e)
            return e
        rows = [(-128, 0), (-84, .02), (-40, -.02), (4, .015), (48, -.015), (92, .02), (136, 0)]
        for k_, (y0, sl) in enumerate(rows):
            box((0, y0, .02), (420, 6.2, .06), asp, 0, (0, 0, sl)); [box((-q*(4.0)*math.sin(sl), y0+q*4.0, .06), (420, 1.8, .14), pav, .02, (0, 0, sl)) for q in (-1, 1)]
            for q in (-1, 1):
                x = -165+rnd.uniform(0, 8)
                while x < 165:
                    n_ = rnd.choice([2, 3, 4, 2]); w = rnd.choice([7., 7.6, 8.2]); W_ = rnd.choice(wl); R_ = rnd.choice(rf+rf[:1]); d, h = 8., 5.4
                    for i in range(n_): xx = x+i*w+w/2; R_ = rf[wl.index(W_) == 2]; v_ = rnd.randrange(2); put(('h', w, wl.index(W_), v_), lambda: house(w, d, h, W_, R_), (xx, y0+q*13.6+xx*sl, 0), sl+(math.pi if rnd.random() < .5 else 0))
                    box((x+n_*w/2, y0+q*6.2+(x+n_*w/2)*sl, .45), (n_*w, .28, .9), wl[2], .03, (0, 0, sl)); x += n_*w+rnd.choice([4.5, 6, 11])
            for i in range(-6, 7):
                x = i*27+(k_ % 2)*13; q = 1 if (i+k_) % 2 else -1; put('lamp', lambda: scan('street_lamp_01'), (x, y0+q*4.7+x*sl, .12), 0, 1., n=1500).visible_shadow = False; noshadow(ball((x, y0+q*4.7+x*sl, 5.75), .17, M('ffb25e', .5, emi=60), n=8)); lamp_((x, y0+q*4.2+x*sl, 5.5), 1100, d=30) if abs(x) < 90 and -60 < y0 < 60 else None
            for i in range(9):
                x = rnd.uniform(-150, 150); q = rnd.choice([-1, 1]); put('car', lambda: scan('covered_car'), (x, y0+q*2.1+x*sl, .06), sl, n=2500)
        for x in (-110, -20, 76, 150): box((x, 4, .03), (6, 300, .06), asp, 0)
BUILD['town'] = b_town
def b_day():
    with world('day'):
        G.uj = plane((0, 0, 900), 1., livery='0b1220'); brand(G.uj); m = clouds(520); ms = m.material_slots[0]; ms.material = ms.material.copy(); t = ms.material.node_tree
        for n in t.nodes:
            if n.type == 'EMISSION': n.inputs[0].default_value = (.42, .55, .74, 1)
            if n.type == 'BSDF_DIFFUSE': n.inputs[0].default_value = (.86, .87, .9, 1)
BUILD['day'] = b_day
DENV = bpy.data.images.load(HERE+'/assets_ph/hdri/kloofendal_48d_partly_cloudy_puresky.hdr', check_existing=True)
def dayl():
    light(d=(-.5, -.75, .62), e=5.2, col='fff0dc', amb=.8, sky=('a9c4e2', '5f93cf', '2f64ab')); ENV.image = DENV; BG2.inputs[1].default_value = .8; sc.view_settings.exposure = -.35; SUN.data.angle = math.radians(1)
def b_rwy():
    with world('rwy'):
        _sky(3400); ob(mesh('ng', grid(1, 3000)), pbr('sparse_grass', 7., '3c4a30', dark=.5)); ob(mesh('rw', lambda bm: _b.ops.create_cube(bm, size=1)), pbr('asphalt_04', 9., rough=.42, dark=.6), (0, 0, .0)).scale = (1400, 46, .1); pt = M('c9ccd0', .55); ob(mesh('tx', lambda bm: _b.ops.create_cube(bm, size=1)), pbr('asphalt_02', 9., rough=.5, dark=.7), (0, 120, .0)).scale = (1400, 24, .08)
        for i in range(-30, 31):
            box((i*22, 0, .055), (12, .6, .02), pt, 0)
            for q in (-1, 1): cyl((i*16, q*24, .2), .09, .4, M('c9a21e', .5), n=10); noshadow(ball((i*16, q*24, .45), .13, M('ffe0b0', .5, emi=60), n=10)); noshadow(ball((i*16, 120+q*13, .35), .1, M('4a8cff', .5, emi=45), n=8))
        for q in (-1, 1): box((0, q*21.6, .055), (1400, .8, .02), pt, 0)
        cg = pbr('corrugated_iron_02', 4., 'aab2ba'); gl = M('ffd9a0', .5, emi=1.5); cn = pbr('concrete_wall_008', 5.)
        for x, w, h in ((-330, 90, 17), (-215, 90, 17), (240, 110, 19)): box((x, 330, h/2), (w, 60, h), cg, .3); box((x, 299.5, h*.42), (w*.72, .4, h*.8), M('394049', .5), .1); [noshadow(box((x-w*.3+j*w*.15, 299.0, h*.9), (3, .5, .5), M('ffe7bd', .5, emi=14), 0)) for j in range(5)]
        box((0, 330, 6), (300, 40, 12), cn, .3); noshadow(box((0, 309.6, 4.4), (290, .3, 3.0), gl, 0)); noshadow(box((0, 309.6, 9.0), (290, .3, 1.7), gl, 0)); [box((-145+j*5, 309.2, 6), (.35, .5, 11), M('4b5157', .5), 0) for j in range(59)]; box((120, 345, 20), (8, 8, 40), cn, .3); lathe([(5, 0), (7.5, 3), (7.5, 6.4), (6.6, 7.6), (0, 7.8)], M('3b424a', .3), (120, 345, 38), n=24); noshadow(lathe([(7.0, 3.1), (7.0, 6.0)], M('bfe6d8', .5, emi=.9), (120, 345, 38.1), n=24, s=(1.08, 1.08, 1)))
        for x in range(-320, 361, 85): cyl((x, 285, 11), .22, 22, M('6d747b', .4, .8)); [noshadow(box((x-1.5+j, 284.6, 22), (.8, .3, .6), M('fff0d2', .5, emi=60), 0)) for j in range(4)]; lamp_((x, 278, 21), 26000, 'ffe2b8', 1, 130)
        for i in range(3): e = plane((-120+i*105, 262, 4.05), 1., livery='0b1220', gear=True); brand(e); e.rotation_euler.z = math.pi/2+.0
        G.jet = plane((0, 0, 4), 1., livery='0b1220', gear=True); brand(G.jet); lights_(G.jet); s = bpy.data.lights.new('ld', 'SPOT'); s.energy = 90000; s.color = srgb('fff1d8'); s.spot_size = .55; s.spot_blend = .8; s.shadow_soft_size = .3; o = link(bpy.data.objects.new('ld', s), G.jet); o.location = (4, 0, -1.6); o.rotation_euler = (0, -math.pi/2+.16, 0)
        for q in (-1, 1): noshadow(ball((4.7, q*2.0, -1.0), .16, M('fff6e6', .5, emi=80), G.jet, n=10))
BUILD['rwy'] = b_rwy
def b_mem():
    with world('mem'):
        _sky(400); m = pbr('granite_tile', 1.6, '2c2f35', rough=.55).copy(); t = m.node_tree; p = t.nodes['Principled BSDF']; L = t.links.new; g = _n1(t, 'NewGeometry'); s = _n1(t, 'SeparateXYZ'); L(g.outputs['Position'], s.inputs[0]); fx = lambda op, a, b: (lambda n: (L(a, n.inputs[0]), setattr(n.inputs[1], 'default_value', b) if not hasattr(b, 'node') else L(b, n.inputs[1]), n.outputs[0])[2])(_n1(t, 'Math', operation=op))
        a = fx('PINGPONG', s.outputs[0], .21); b = fx('PINGPONG', s.outputs[1], .25); r2 = fx('ADD', fx('MULTIPLY', a, a), fx('MULTIPLY', b, b)); k = fx('POWER', fx('SUBTRACT', fx('ADD', r2, 0), -.03) if 0 else fx('ADD', r2, .02), -1.1); inx = fx('LESS_THAN', fx('ABSOLUTE', s.outputs[0], 0), 13.5*.42); iny = fx('LESS_THAN', fx('ABSOLUTE', fx('SUBTRACT', s.outputs[1], 2.25), 0), 2.6); w = fx('MULTIPLY', fx('MULTIPLY', k, inx), iny); w = fx('MULTIPLY', w, .0014)
        base = p.inputs['Base Color'].links[0].from_socket; mm = _n1(t, 'Mix', data_type='RGBA', blend_type='MULTIPLY'); mm.inputs['Factor'].default_value = 1; mm.clamp_result = False; L(base, mm.inputs['A']); mm.inputs['B'].default_value = (9, 4.2, 1.5, 1); L(mm.outputs['Result'], p.inputs['Emission Color']); L(w, p.inputs['Emission Strength'])
        ob(mesh('mg', grid(1, 60)), m); G.cd = []; rnd = random.Random(3); wx = bpy.data.materials.new('wax'); wx.use_nodes = True; t = wx.node_tree; p = t.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (.72, .62, .46, 1); p.inputs['Roughness'].default_value = .42; tc = _n1(t, 'TexCoord'); s = _n1(t, 'SeparateXYZ'); t.links.new(tc.outputs['Object'], s.inputs[0]); r = _n1(t, 'MapRange', interpolation_type='SMOOTHSTEP'); r.inputs['From Min'].default_value = -.02; r.inputs['From Max'].default_value = .1; r.inputs['To Max'].default_value = .5; t.links.new(s.outputs[2], r.inputs[0]); p.inputs['Emission Color'].default_value = (1, .42, .12, 1); t.links.new(r.outputs[0], p.inputs['Emission Strength'])
        fl = bpy.data.materials.new('flame'); fl.use_nodes = True; t = fl.node_tree; t.nodes.clear(); tc = _n1(t, 'TexCoord'); s = _n1(t, 'SeparateXYZ'); t.links.new(tc.outputs['Object'], s.inputs[0]); r = _n1(t, 'ValToRGB'); q = _n1(t, 'Math', operation='MULTIPLY'); q.inputs[1].default_value = 14; t.links.new(s.outputs[2], q.inputs[0]); t.links.new(q.outputs[0], r.inputs[0]); e = r.color_ramp; e.elements[0].color = (.05, .12, .5, 1); e.elements[1].color = (1, .42, .08, 1); x = e.elements.new(.22); x.color = (1, .5, .14, 1); x = e.elements.new(.45); x.color = (1, .82, .45, 1); em = _n1(t, 'Emission'); em.inputs[1].default_value = 5; t.links.new(r.outputs[0], em.inputs[0]); o = _n1(t, 'OutputMaterial'); t.links.new(em.outputs[0], o.inputs[0])
        for i in range(270):
            c, r_ = i % 27, i//27; x, y = (c-13)*.42+rnd.uniform(-.012, .012), r_*.5+rnd.uniform(-.012, .012); h = .18*rnd.uniform(.72, 1.18); q = lathe([(0, -.09), (.044, -.09), (.045, .085), (.043, .0895), (.036, .088), (.03, .082), (0, .078)], wx, (x, y, h/2), n=28); q.scale.z = h/.18; q.rotation_euler.z = rnd.uniform(0, 6); cyl((x, y, h*.93+.012), .0016, .024, M('15110d', .9), n=8)
            G.cd.append(noshadow(lathe([(0, 0), (.0065, .006), (.0098, .017), (.0095, .028), (.0065, .044), (.0025, .062), (0, .07)], fl, (x, y, h*.93+.012), n=14)))
BUILD['mem'] = b_mem
