"""Real places: a 360 photo stood up around the scene. The photo floor lies flat on the ground and takes shadows and reflections,
the rest of the photo stands around it, and the same photo lights every object. Also scanned surfaces (PBR) and scanned props."""
import kit, sets, real
from props import *
from real import _mats, _n1, BG2, ENV, _hs, _mx, _lp, BG
PHA = HERE+'/assets_ph'; STG = {}; WS = {}; CUR = {'s': None}
NV = dict(w=('wave', 'event', dict(h=2.2, rot=90, at=(0, -4))), s=('slab', 'event', dict(h=2.2, rot=40, at=(0, -4))), d=('dual', 'dance', dict(h=1.8, rot=0, at=(0, -4))), r=('rad', 'shop', dict(h=1.9, rot=-27, at=(.5, -4))),
 h=('hand', 'surgery', dict(h=2.6, rot=-72, at=(0, -2.6))), t=('tube', 'lab', dict(h=2.4, rot=-80, at=(0, -2))), sl=('slice', 'dance', dict(h=1.8, rot=-60, at=(0, -3))), tw=('two', 'dance', dict(h=1.8, rot=128, at=(0, -3))), us=('us', 'dance', dict(h=1.8, rot=60, at=(0, -2))),
 p=('pair', 'event', dict(h=2.2, rot=66, at=(0, -4))), m=('match', 'event', dict(h=2.2, rot=70, at=(0, -4))), tb=('tab', 'kitchen', dict(h=2.0, rot=-108, at=(0, -1.6))), sf=('safe', 'kitchen', dict(h=2.0, rot=70, at=(0, -1.6))), cs=('case', 'old', dict(exp=.3, h=2.0, rot=140, at=(0, -1.5), z=-.86)), lw=('law', 'old', dict(h=2.0, rot=-60, at=(0, -1.5))))
def pbr(name, size=1., tint=None, rough=1., bump=1., obj=False, dark=1., metal=0., rot=0.):
    """scanned surface laid on from all sides (box projection), size = metres one picture covers; tint recolours it, keeping its light and dark"""
    k = ('pbr', name, size, tint, rough, bump, obj, dark, rot)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; t = m.node_tree; L = t.links.new; p = t.nodes['Principled BSDF']; g = _n1(t, 'TexCoord') if obj else _n1(t, 'NewGeometry'); mp = _n1(t, 'Mapping'); L(g.outputs['Object' if obj else 'Position'], mp.inputs[0]); mp.inputs['Scale'].default_value = (1/size,)*3; mp.inputs['Rotation'].default_value = (0, 0, rot) if not hasattr(rot, '__len__') else rot
    def im(f, cs): q = _n1(t, 'TexImage'); q.image = bpy.data.images.load(f'{PHA}/tex/{name}/{f}.jpg', check_existing=True); q.image.colorspace_settings.name = cs; q.projection = 'BOX'; q.projection_blend = .25; L(mp.outputs[0], q.inputs[0]); return q
    d = im('diff', 'sRGB'); out = d.outputs[0]
    if tint: h = _n1(t, 'HueSaturation'); h.inputs['Saturation'].default_value = 0; L(out, h.inputs['Color']); x = _n1(t, 'Mix', data_type='RGBA', blend_type='MULTIPLY'); x.inputs['Factor'].default_value = 1; L(h.outputs[0], x.inputs['A']); c = srgb(tint); i = d.image; px = np.empty(i.size[0]*i.size[1]*4, 'f4'); i.pixels.foreach_get(px); mean = max(.02, float((px[::404]**2.2).mean())); x.inputs['B'].default_value = (*[v_/mean for v_ in c], 1); x.clamp_result = False; out = x.outputs['Result']
    if dark != 1: x = _n1(t, 'Mix', data_type='RGBA', blend_type='MULTIPLY'); x.inputs['Factor'].default_value = 1; L(out, x.inputs['A']); x.inputs['B'].default_value = (dark,)*3+(1,); out = x.outputs['Result']
    L(out, p.inputs['Base Color']); p.inputs['Metallic'].default_value = metal
    if os.path.exists(f'{PHA}/tex/{name}/rough.jpg'): r = _n1(t, 'Math', operation='MULTIPLY'); r.use_clamp = True; r.inputs[1].default_value = rough; L(im('rough', 'Non-Color').outputs[0], r.inputs[0]); L(r.outputs[0], p.inputs['Roughness'])
    if os.path.exists(f'{PHA}/tex/{name}/nor.jpg'): b = _n1(t, 'NormalMap'); b.inputs[0].default_value = bump; L(im('nor', 'Non-Color').outputs[0], b.inputs[1]); L(b.outputs[0], p.inputs['Normal'])
    _mats[k] = m; return m
import numpy as np
def scan(name, p=(0, 0, 0), rz=0., s=1., parent=None, only=None, tint=None, rot=None, center=True):
    """scanned prop from Poly Haven; only = part of the names wanted. Its middle stands on p"""
    with bpy.data.libraries.load(f'{PHA}/mod/{name}/{name}.blend') as (a, b): b.objects = [n for n in a.objects if not n.startswith(('wdg', 'WGT')) and (only is None or any(o in n for o in only))]
    e = empty(p, parent); O_ = [o for o in b.objects if o]; ms = [o for o in O_ if o.type == 'MESH']; W_ = {}; bpy.context.view_layer.update()
    for o in O_: link(o)
    bpy.context.view_layer.update()
    for o in ms: W_[o] = o.matrix_world.copy()
    B = [W_[o]@Vector(c) for o in ms for c in o.bound_box]; c = Vector(((min(q.x for q in B)+max(q.x for q in B))/2, (min(q.y for q in B)+max(q.y for q in B))/2, min(q.z for q in B)))
    for o in ms: o.animation_data_clear(); o.constraints.clear(); o.parent = e; o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_basis = Matrix.Translation(-c)@W_[o] if center else W_[o]
    for o in O_:
        if o not in ms: bpy.data.objects.remove(o)
    e.rotation_euler = rot or (0, 0, rz); e.scale = (s,)*3; e.name = name; e['size'] = [max(q[i] for q in B)-min(q[i] for q in B) for i in range(3)]
    if tint:
        for o in ms:
            for sl in o.material_slots:
                m = sl.material = sl.material.copy(); t = m.node_tree; q = next((n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'), None); l = q.inputs['Base Color'].links[0] if q and q.inputs['Base Color'].links else None
                if l: x = _n1(t, 'Mix', data_type='RGBA', blend_type='MULTIPLY'); x.inputs['Factor'].default_value = 1; src = l.from_socket; t.links.new(src, x.inputs['A']); x.inputs['B'].default_value = (*tint, 1); x.clamp_result = False; t.links.new(x.outputs['Result'], q.inputs['Base Color'])
    return e
def studio(n): w, p, k = NV[n]; stage(w, p, **k)
PL = dict(airport='rostock_laage_airport', shop='autoshop_01', event='events_hall_interior', surgery='surgery', ward='hospital_room_2', ware='industrial_pipe_and_valve_02', subway='subway_entrance', old='old_room', lab='vintage_measuring_lab', reading='reading_room', dance='dancing_hall', white='photo_studio_01', quad='school_quad', kitchen='brown_photostudio_02')
# where floor meets wall (or the nearest thing standing on the floor) in each photo: (x of 2000, y of 1000)
FL = dict(
 airport=[(0,541),(215,543),(480,543),(550,541),(620,533),(690,527),(720,533),(760,535),(830,543),(880,545),(930,547),(1000,550),(1020,554),(1110,554),(1130,547),(1190,545),(1270,533),(1370,521),(1430,522),(1440,544),(1550,544),(1565,538),(1670,542),(1700,536),(1850,535)],
 shop=[(20,552),(60,550),(80,582),(115,582),(130,548),(230,548),(240,565),(270,565),(280,535),(530,533),(542,556),(565,556),(575,545),(700,545),(760,540),(795,558),(960,545),(1030,548),(1105,552),(1175,552),(1190,535),(1330,535),(1340,552),(1360,552),(1370,535),(1520,540),(1521,598),(1558,598),(1562,535),(1610,552),(1750,556),(1760,530),(1900,535),(1902,587),(1938,587),(1942,550)],
 dance=[(0,530),(50,538),(200,543),(370,538),(480,533),(610,539),(800,532),(1020,532),(1150,540),(1300,543),(1450,538),(1550,532),(1640,537),(1700,547),(1810,547),(1830,537),(1900,535)],
 event=[(0,600),(150,690),(300,700),(470,695),(640,640),(660,585),(720,585),(740,535),(900,537),(910,560),(965,560),(980,535),(1100,555),(1250,572),(1400,575),(1550,560),(1660,540),(1800,535),(1960,535)],
 ware=[(0,562),(95,570),(210,576),(230,535),(440,555),(480,555),(560,585),(630,585),(700,590),(730,575),(830,600),(980,620),(990,588),(1030,585),(1035,560),(1255,565),(1300,590),(1480,590),(1580,586),(1600,545),(1740,550),(1890,558),(1950,580)],
 subway=[(0,600),(30,612),(110,614),(250,600),(400,570),(520,520),(560,508),(620,520),(700,570),(800,640),(890,690),(1000,710),(1270,705),(1400,660),(1510,590),(1520,550),(1850,555)],
 old=[(0,625),(50,618),(145,620),(285,625),(460,595),(570,615),(800,612),(940,595),(1100,615),(1250,617),(1430,592),(1550,615),(1700,625),(1900,615),(1910,625)],
 ward=[(0,660),(200,690),(300,700),(510,665),(750,712),(1010,665),(1160,700),(1220,600),(1300,600),(1330,700),(1480,720),(1700,730),(1900,740)],
 surgery=[(0,640),(120,650),(250,660),(800,700),(870,720),(1000,690),(1060,660),(1270,695),(1400,720),(1700,745),(1850,725),(1950,690)],
 kitchen=[(0,690),(150,650),(190,690),(230,697),(340,660),(400,630),(650,660),(700,700),(900,712),(1100,700),(1350,735),(1500,725),(1660,690),(1700,670),(1720,712),(1830,715),(1850,700)],
 lab=[(0,640),(1000,640)])
def edge(name, h, N=240):
    """distance from the photo camera to the wall foot for N directions, measured from the photo centre, anticlockwise"""
    P = sorted(FL[name]); P = [(P[-1][0]-2000, P[-1][1])]+P+[(P[0][0]+2000, P[0][1])]; o = []
    for i in range(N): x = (1000-2000*i/N) % 2000; y = max(537., float(np_i(x, [p[0] for p in P], [p[1] for p in P]))); o.append(h/math.tan(math.radians((y-500)*.18)))
    return o
from real import np_interp as np_i
sc.eevee.shadow_pool_size = '256'; sc.eevee.fast_gi_method = 'GLOBAL_ILLUMINATION'; sc.eevee.fast_gi_resolution = '4'; sc.eevee.fast_gi_distance = 8; sc.eevee.fast_gi_thickness_near = .25
_hs.inputs['Saturation'].default_value = .85
_em = _n1(W.node_tree, 'Mapping'); _tc0 = _n1(W.node_tree, 'TexCoord'); W.node_tree.links.new(_tc0.outputs['Generated'], _em.inputs[0]); W.node_tree.links.new(_em.outputs[0], ENV.inputs[0])
def stage(world, name, h=1.6, R=60., rot=0., at=(0, 0), k=1., rough=.24, sun=1., floor=None, z=0., tone=1., blur=0, exp=0.):
    """rot: degrees; which way of the photo faces +y (0 = photo centre). at: where the photo camera stood. h: its height (bigger = bigger room)"""
    f = f'{PHA}/st/{PL[name]}'; im = bpy.data.images.load(f+('_c' if name == 'ware' else '')+'.jpg', check_existing=True); im.colorspace_settings.name = 'Non-Color'; lt = bpy.data.images.load(f+'_l.hdr', check_existing=True)
    a = math.radians(90+rot)                                       # photo centre looks along +x
    def photo(t):
        L = t.links.new; g = _n1(t, 'NewGeometry'); s = _n1(t, 'VectorMath', operation='SUBTRACT'); L(g.outputs['Position'], s.inputs[0]); s.inputs[1].default_value = (at[0], at[1], z+h)
        r = _n1(t, 'VectorRotate', rotation_type='Z_AXIS'); r.inputs['Angle'].default_value = -a; L(s.outputs[0], r.inputs['Vector']); nm = _n1(t, 'VectorMath', operation='NORMALIZE'); L(r.outputs[0], nm.inputs[0]); e = _n1(t, 'TexEnvironment'); e.image = im; e.interpolation = 'Cubic'; L(nm.outputs[0], e.inputs[0])
        gm = _n1(t, 'Gamma'); gm.inputs[1].default_value = 2.2; L(e.outputs[0], gm.inputs[0]); o = _n1(t, 'VectorMath', operation='SUBTRACT'); o.inputs[0].default_value = (1.004,)*3; L(gm.outputs[0], o.inputs[1]); d = _n1(t, 'VectorMath', operation='DIVIDE'); L(gm.outputs[0], d.inputs[0]); L(o.outputs[0], d.inputs[1])
        q = _n1(t, 'VectorMath', operation='MULTIPLY'); q.inputs[1].default_value = (tone,)*3; L(d.outputs[0], q.inputs[0]); return q.outputs[0], g
    m = bpy.data.materials.new('wall_'+world); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); c, g = photo(t); e = _n1(t, 'Emission'); t.links.new(c, e.inputs[0]); o = _n1(t, 'OutputMaterial'); tr = _n1(t, 'BsdfTransparent'); mx = _n1(t, 'MixShader'); t.links.new(g.outputs['Backfacing'], mx.inputs[0]); t.links.new(e.outputs[0], mx.inputs[1]); t.links.new(tr.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], o.inputs[0])
    D = [min(q, R) for q in edge(name, h)]; N = len(D); cs = [(math.cos(a+2*math.pi*i/N), math.sin(a+2*math.pi*i/N)) for i in range(N)]; up = 1.1*sorted(D)[N//2]
    def dome(bm):
        rows = [[bm.verts.new((d*u*c, d*u*s_, zz)) for d, (c, s_) in zip(D, cs)] for zz, u in ((0, 1), (up*.5, 1), (up*.9, 1), (up*1.15, .8), (up*1.3, .5), (up*1.36, .2))]; top = bm.verts.new((0, 0, up*1.38))
        for p, q in zip(rows, rows[1:]):
            for i in range(N): bm.faces.new([p[(i+1) % N], p[i], q[i], q[(i+1) % N]])
        for i in range(N): bm.faces.new([rows[-1][(i+1) % N], rows[-1][i], top])
    w = noshadow(ob(mesh(('dome', world), dome, False), m, (at[0], at[1], z)))
    fm = bpy.data.materials.new('floor_'+world); fm.use_nodes = True; t = fm.node_tree; p = t.nodes['Principled BSDF']; c, g = photo(t); L = t.links.new
    mr = _n1(t, 'VertexColor', layer_name='far')                 # 1 at the wall foot: the plain photo, so floor and wall join without a line
    alb = _n1(t, 'VectorMath', operation='MINIMUM'); alb.inputs[1].default_value = (.8,)*3; q = _n1(t, 'VectorMath', operation='MULTIPLY'); q.inputs[1].default_value = (.86*k/tone,)*3; L(c, q.inputs[0]); L(q.outputs[0], alb.inputs[0]); L(alb.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = rough; p.inputs['Specular IOR Level'].default_value = .5
    e = _n1(t, 'Emission'); L(c, e.inputs[0]); mx = _n1(t, 'MixShader'); L(mr.outputs[0], mx.inputs[0]); L(p.outputs[0], mx.inputs[1]); L(e.outputs[0], mx.inputs[2]); L(mx.outputs[0], t.nodes['Material Output'].inputs[0])
    def disc(bm):
        ly = bm.verts.layers.float_color.new('far'); U = [0, .35, .7, .85, 1]; V = [[bm.verts.new((d*u*c, d*u*s_, 0)) for d, (c, s_) in zip(D, cs)] for u in U[1:]]; ce = bm.verts.new((0, 0, 0))
        for q, v in zip(U[1:], V):
            k_ = max(0, (q-.7)/.3)
            for x in v: x[ly] = (k_, k_, k_, 1)
        for i in range(N): bm.faces.new([ce, V[0][i], V[0][(i+1) % N]])
        for p, q in zip(V, V[1:]):
            for i in range(N): bm.faces.new([p[i], q[i], q[(i+1) % N], p[(i+1) % N]])
    fl = ob(mesh(('disc', world), disc), floor or fm, (at[0], at[1], z)); fl.visible_shadow = False
    STG[world] = dict(img=lt, rot=a, sun=sun, tone=tone, exp=exp, wall=w, floor=fl); return STG[world]
_light1 = kit.light; _last = [()]
def light(*a, **k):
    """in a photo place: soft key from above on top of the photo's own light; elsewhere the older light"""
    _last[0] = (a, k); s = CUR['s']; _light1(*a, **k)
    if s: SUN.data.energy = 2.1*s['sun']; SUN.data.color = (1, .965, .92); SUN.data.angle = math.radians(14); BG2.inputs[1].default_value = 1.25*s['tone']; sc.view_settings.exposure = .5+s['exp']+k.get('exp', 0.)
kit.light = light
_use0 = kit.use
def use(*n):
    _use0(*n); s = next((STG[x] for x in n if x in STG), None); CUR['s'] = s
    if s: ENV.image = s['img']; _em.inputs['Rotation'].default_value = (0, 0, -s['rot']); _hs.inputs['Saturation'].default_value = .9
    else: ENV.image = WHSE; _em.inputs['Rotation'].default_value = (0, 0, 0); _hs.inputs['Saturation'].default_value = .25
    light(*_last[0][0], **_last[0][1])
WHSE = ENV.image; kit.use = use
