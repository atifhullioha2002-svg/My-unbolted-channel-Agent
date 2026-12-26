"""Realistic look: photo-lit world, worn materials, detailed suitcase / scanner / belt / hall. Loaded after sets.py and replaces its parts."""
import kit, sets
from kit import *
from sets import *
from mathutils import noise
v = sc.eevee; v.use_raytracing = True; v.ray_tracing_method = 'SCREEN'; v.ray_tracing_options.resolution_scale = os.environ.get('RTS', '4'); v.fast_gi_method = 'GLOBAL_ILLUMINATION'
v.shadow_ray_count = 2; v.shadow_step_count = 6; v.shadow_resolution_scale = 1.; v.taa_render_samples = int(os.environ.get('SPP', 8)); SUN.data.use_shadow_jitter = False
sc.view_settings.look = 'AgX - High Contrast'
# ---- light: indoor photo for reflections and fill, the old gradient only where the camera looks straight at the sky
def _n1(t, k, **kw):
    n = t.nodes.new('ShaderNode'+k)
    for a, b in kw.items(): setattr(n, a, b)
    return n
_t = W.node_tree; ENV = _n1(_t, 'TexEnvironment'); ENV.image = bpy.data.images.load(HERE+'/hdri/warehouse.exr'); _hs = _n1(_t, 'HueSaturation'); _hs.inputs['Saturation'].default_value = .25
BG2 = _n1(_t, 'Background'); _mx = _n1(_t, 'MixShader'); _lp = _n1(_t, 'LightPath'); _t.links.new(ENV.outputs[0], _hs.inputs['Color']); _t.links.new(_hs.outputs[0], BG2.inputs[0])
_t.links.new(_lp.outputs['Is Camera Ray'], _mx.inputs[0]); _t.links.new(BG2.outputs[0], _mx.inputs[1]); _t.links.new(BG.outputs[0], _mx.inputs[2]); _t.links.new(_mx.outputs[0], kit._o.inputs[0])
_light = kit.light
def light(d=(-.55, -.6, .75), e=4.2, col='ffeeda', amb=.62, sky=('e6ebef', 'bcd5ea', '8fb4d6'), exp=0.):
    _light(d, e*.62, 'ffe9d0' if col == 'ffeeda' else col, amb*.8, ('9fb4c4', '8fb3d3', '5f8fc0') if sky[0] == 'e6ebef' else sky, exp-.42); BG2.inputs[1].default_value = amb*.62; SUN.data.angle = math.radians(9)
kit.light = light
# ---- materials with grain, smudges and fine bumps
def _tone(c, metal): 
    s = srgb(c); g = sum(s)/3; s = [g+(x-g)*.93 for x in s]; k = min(1, (.9 if metal else .56)/max(max(s), .001)); return tuple(max(.004, x*k) for x in s)
def _tex(m, kind, rough, bump, scale):
    t = m.node_tree; p = t.nodes['Principled BSDF']; tc = _n1(t, 'TexCoord'); L = t.links.new
    n = _n1(t, 'TexNoise'); n.inputs['Scale'].default_value = 5; n.inputs['Detail'].default_value = 4; L(tc.outputs['Object'], n.inputs['Vector'])
    r = _n1(t, 'MapRange'); r.inputs['From Min'].default_value = .3; r.inputs['From Max'].default_value = .7; r.inputs['To Min'].default_value = max(.03, rough*.78); r.inputs['To Max'].default_value = min(1, rough*1.3); L(n.outputs[0], r.inputs[0]); L(r.outputs[0], p.inputs['Roughness'])
    mp = _n1(t, 'Mapping'); L(tc.outputs['Object'], mp.inputs[0]); b = _n1(t, 'Bump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .002
    if kind == 'cloth':
        mp.inputs['Scale'].default_value = (scale,)*3; w = _n1(t, 'TexWave'); w.inputs['Scale'].default_value = 1; w2 = _n1(t, 'TexWave', bands_direction='Z'); w2.inputs['Scale'].default_value = 1; a = _n1(t, 'Math'); L(mp.outputs[0], w.inputs[0]); L(mp.outputs[0], w2.inputs[0]); L(w.outputs[1], a.inputs[0]); L(w2.outputs[1], a.inputs[1]); L(a.outputs[0], b.inputs['Height'])
    else:
        mp.inputs['Scale'].default_value = (3, scale, scale) if kind == 'brush' else (scale,)*3; q = _n1(t, 'TexNoise'); q.inputs['Scale'].default_value = 1; q.inputs['Detail'].default_value = 2; L(mp.outputs[0], q.inputs['Vector']); L(q.outputs[0], b.inputs['Height'])
    L(b.outputs[0], p.inputs['Normal']); return n, p, t
WOODC = {'7a4b2a', '5e3a20', '5a3a22', '6b4327', 'a9764a', 'b98650'}
def WOOD(c):
    """varnished wood: long wavy grain, darker streaks, fine pores"""
    k = ('wood', c)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; t = m.node_tree; L = t.links.new; p = t.nodes['Principled BSDF']; tc = _n1(t, 'TexCoord'); mp = _n1(t, 'Mapping'); mp.inputs['Scale'].default_value = (.55, 7, 7) if c != 'b98650' else (7, 7, .55); L(tc.outputs['Object'], mp.inputs[0])
    n = _n1(t, 'TexNoise'); n.inputs['Scale'].default_value = 2.2; n.inputs['Detail'].default_value = 9; n.inputs['Roughness'].default_value = .65; n.inputs['Distortion'].default_value = 1.1; L(mp.outputs[0], n.inputs['Vector']); cr = _n1(t, 'ValToRGB'); e = cr.color_ramp; b = srgb({'b98650': 'a98660', 'a9764a': '8f6b4c', '6b4327': '6b4a33', '7a4b2a': '6f4c34'}.get(c, c)); e.elements[0].position = .32; e.elements[0].color = (*[x*.38 for x in b], 1); e.elements[1].position = .66; e.elements[1].color = (*[min(.5, x*1.15) for x in b], 1); q = e.elements.new(.5); q.color = (*[x*.8 for x in b], 1); L(n.outputs[0], cr.inputs[0]); L(cr.outputs[0], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = .42; bu = _n1(t, 'Bump'); bu.inputs['Strength'].default_value = .12; bu.inputs['Distance'].default_value = .004; L(n.outputs[0], bu.inputs['Height']); L(bu.outputs[0], p.inputs['Normal']); _mats[k] = m; return m
def M(c, rough=.5, metal=0., emi=0., a=1., spec=.4):
    c = {'33486f': '34383e'}.get(c, c)
    if c in WOODC and not emi and a >= 1 and metal == 0: return WOOD(c)
    k = ('real', c, rough, metal, emi, a, spec)
    if k in _mats: return _mats[k]
    if emi or a < 1: return _M0(c, rough, metal, emi, a, spec)
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; s = _tone(c, metal)
    p.inputs['Base Color'].default_value = (*s, 1); p.inputs['Metallic'].default_value = 1. if metal > .4 else metal; p.inputs['Specular IOR Level'].default_value = .5
    if metal > .4: _tex(m, 'brush', max(.22, rough), .08, 420)
    elif rough >= .75: _tex(m, 'fine', rough, .4, 1000); p.inputs['Sheen Weight'].default_value = .12 if max(s) > .08 else .02
    elif c in SKIN: _tex(m, 'fine', .45, .12, 700); p.inputs['Subsurface Weight'].default_value = .15; p.inputs['Subsurface Radius'].default_value = (.012, .005, .003); p.inputs['Subsurface Scale'].default_value = 1
    else: _tex(m, 'fine', rough, .1, 650)
    _mats[k] = m; return m
_mats = kit._mats; _M0 = kit.M; kit.M = sets.M = M
def SHELL(c):
    """moulded polycarbonate: satin with a fine cross-hatch grain under a thin gloss coat"""
    k = ('shell', c)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*[x*.8 for x in _tone(c, 0)], 1); _tex(m, 'fine', .36, .22, 1300); gb = _n1(m.node_tree, 'NewGeometry'); bx = _n1(m.node_tree, 'Mix', data_type='RGBA'); bx.inputs['A'].default_value = p.inputs['Base Color'].default_value; bx.inputs['B'].default_value = (.035, .037, .042, 1); m.node_tree.links.new(gb.outputs['Backfacing'], bx.inputs['Factor']); m.node_tree.links.new(bx.outputs['Result'], p.inputs['Base Color'])
    p.inputs['Coat Weight'].default_value = .3; p.inputs['Coat Roughness'].default_value = .16; _mats[k] = m; return m
def FLOORM(c1='918f8a', c2='7f7e7a', size=1.2):
    """polished terrazzo tiles with stone chips and thin joints"""
    k = ('terrazzo', c1, size)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; t = m.node_tree; L = t.links.new; p = t.nodes['Principled BSDF']; g = _n1(t, 'NewGeometry')
    vo = _n1(t, 'TexVoronoi'); vo.inputs['Scale'].default_value = 60; L(g.outputs['Position'], vo.inputs['Vector']); cr = _n1(t, 'ValToRGB'); e = cr.color_ramp; e.interpolation = 'CONSTANT'
    sp = _n1(t, 'SeparateColor'); L(vo.outputs['Color'], sp.inputs[0]); L(sp.outputs[0], cr.inputs[0]); cols = [(0, c1), (.62, '7e7b75'), (.76, 'b5b2ab'), (.88, '66625c'), (.95, '4f463e')]
    while len(e.elements) < 5: e.elements.new(.5)
    for q, (pos, c) in zip(e.elements, cols): q.position = pos; q.color = (*srgb(c), 1)
    ed = _n1(t, 'MapRange'); ed.inputs['From Min'].default_value = .25; ed.inputs['From Max'].default_value = .55; L(vo.outputs['Distance'], ed.inputs[0]); mx = _n1(t, 'Mix', data_type='RGBA'); L(ed.outputs[0], mx.inputs['Factor']); L(cr.outputs[0], mx.inputs['A']); mx.inputs['B'].default_value = (*srgb(c1), 1)
    b = _n1(t, 'TexBrick'); b.offset = 0; b.inputs['Scale'].default_value = 1; b.inputs['Brick Width'].default_value = b.inputs['Row Height'].default_value = size; b.inputs['Mortar Size'].default_value = .004; L(g.outputs['Position'], b.inputs['Vector']); b.inputs['Color1'].default_value = b.inputs['Color2'].default_value = (1, 1, 1, 1); b.inputs['Mortar'].default_value = (.25, .25, .25, 1)
    ml = _n1(t, 'Mix', data_type='RGBA', blend_type='MULTIPLY'); ml.inputs['Factor'].default_value = 1; L(mx.outputs['Result'], ml.inputs['A']); L(b.outputs['Color'], ml.inputs['B']); L(ml.outputs['Result'], p.inputs['Base Color'])
    n = _n1(t, 'TexNoise'); n.inputs['Scale'].default_value = 1.3; n.inputs['Detail'].default_value = 6; L(g.outputs['Position'], n.inputs['Vector']); r = _n1(t, 'MapRange'); r.inputs['From Min'].default_value = .35; r.inputs['From Max'].default_value = .65; r.inputs['To Min'].default_value = .14; r.inputs['To Max'].default_value = .3; L(n.outputs[0], r.inputs[0]); L(r.outputs[0], p.inputs['Roughness'])
    _mats[k] = m; return m
_TILE0 = kit.TILE
def TILE(c1, c2, size=1.2, rough=.35, gap=.012): return FLOORM() if c1 == 'c4c8cb' else _TILE0(c1, c2, size, rough, gap)
kit.TILE = sets.TILE = TILE
def RUB(c='1b1d21', rough=.62): return M(c, rough)
# ---- moulded shell half: rounded box with ribs that run along the case and wrap over both ends
def shellmesh(L, w, h, sg, r=.05, amp=.0032):
    def f(bm):
        nx, ny, nz = 44, 60, 12; hx, hy = L/2, w/2; V = {}
        def put(x, y, z):
            q = Vector((clamp(x, -hx+r, hx-r), clamp(y, -hy+r, hy-r), clamp(z, 0, h-r))); d = Vector((x, y, z))-q
            if d.length > 1e-6: d.normalize(); p = q+d*r
            else: p = Vector((x, y, z)); d = Vector((0, 0, 1))
            if abs(y) < hy-.03: g = .5+.5*math.cos(2*math.pi*y/.034); k = min(1, (hy-.03-abs(y))/.012)*min(1, max(0, (z-.018)/.012)) if abs(x) > hx-r else min(1, (hy-.03-abs(y))/.012); p += d*amp*(g**.6)*k*(1 if abs(d.y) < .6 else 0)
            return p
        def grid(fn, a, b, flip):
            R_ = [[bm.verts.new(fn(i/a, j/b)) for j in range(b+1)] for i in range(a+1)]
            for i in range(a):
                for j in range(b): F_ = [R_[i][j], R_[i+1][j], R_[i+1][j+1], R_[i][j+1]]; bm.faces.new(F_ if not flip else F_[::-1])
        cx = lambda u, n: -n+2*n*u
        grid(lambda a, b: put(cx(a, hx), cx(b, hy), h), nx, ny, 0)
        for s_ in (-1, 1): grid(lambda a, b: put(s_*hx, cx(a, hy), h*b), ny, nz, s_ < 0); grid(lambda a, b: put(cx(a, hx), s_*hy, h*b), nx, nz, s_ > 0)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=2e-4)
        if sg < 0:
            for q in bm.verts: q.co.z *= -1
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update()
        if sum(f_.normal.z*f_.calc_area() for f_ in bm.faces)*sg < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return mesh(('shellmesh', L, w, h, sg), f)
_Bag0 = sets.Bag
class Bag(_Bag0):
    def __init__(s, parent=None, col='c9402f', full=False, ghostly=False):
        if full or ghostly: _Bag0.__init__(s, parent, col, full, ghostly); return
        s.root = empty((0, 0, 0), parent); s.c = col; s.rb = []; s.base = b = empty((0, 0, 0), s.root); mt = SHELL({'c9402f': '7d1512', '3b9d8f': '1f5f5a'}.get(col, col)); al = M('b4b8bd', .28, .9); bl = M('17181b', .45)
        s.sh = [ob(shellmesh(.55, .37, .103, q), mt, (0, 0, q*.007), parent=b) for q in (1, -1)]
        box((0, 0, 0), (.546, .366, .02), M('202226', .8), .009, parent=b, seg=3)                                             # zip tape
        for q in (-1, 1):                                                                                                      # zip teeth lines
            box((0, q*.1832, 0), (.47, .002, .005), M('0e0f11', .4), .001, parent=b); box((q*.2732, 0, 0), (.002, .29, .005), M('0e0f11', .4), .001, parent=b)
        for x in (-.05, -.075): box((x, -.187, -.001), (.02, .004, .009), al, .0015, parent=b); box((x-.018, -.189, -.004), (.026, .003, .007), al, .001, parent=b)
        box((.0, -.187, .0), (.052, .012, .034), bl, .005, parent=b, seg=3); box((.0, -.1935, .006), (.034, .002, .008), al, .0008, parent=b); cyl((.0, -.194, -.008), .004, .003, al, (math.pi/2, 0, 0), b)   # lock
        tube([(-.085, -.183, .03), (-.083, -.205, .03), (-.07, -.212, .03), (.07, -.212, .03), (.083, -.205, .03), (.085, -.183, .03)], .0075, bl, b)
        for q in (-1, 1): box((q*.086, -.184, .03), (.034, .008, .026), bl, .004, parent=b)
        tube([(.268, -.07, .02), (.293, -.068, .02), (.3, -.055, .02), (.3, .055, .02), (.293, .068, .02), (.268, .07, .02)], .0085, bl, b)
        for q in (-1, 1): box((.273, q*.072, .02), (.01, .032, .028), bl, .004, parent=b)
        box((.274, 0, -.055), (.012, .22, .04), bl, .004, parent=b); 
        for q in (-1, 1): box((.279, q*.07, -.055), (.008, .03, .026), al, .003, parent=b)
        for q in (-1, 1):                                                                                                      # twin spinner wheels
            for z in (-.062, .062):
                box((-.277, q*.135, z), (.02, .05, .046), bl, .008, parent=b, seg=3)
                for d in (-.011, .011): cyl((-.302, q*.135+d, z), .022, .012, M('24262a', .55), (math.pi/2, 0, 0), b, bev=.003); cyl((-.302, q*.135+d*1.55, z), .011, .004, M('8f949a', .35, .8), (math.pi/2, 0, 0), b)
        tube([(.29, .045, .02), (.306, .05, .035), (.308, .055, .055), (.296, .058, .07)], .0025, M('3a2a20', .6), b); q = box((.285, .06, .085), (.004, .05, .075), M('5b3a26', .55), .003, parent=b); q.rotation_euler = (.15, .1, 0); box((.2875, .06, .085), (.002, .036, .045), M('e8e4da', .5), .001, (.15, .1, 0), b)
sets.Bag = Bag
# ---- belt: matt rubber with a woven grain, vulcanised joints, steel frame with bolts and side rollers
_Belt0 = sets.Belt
class Belt(_Belt0):
    def __init__(s, x0, x1, z=.72, w=.62, parent=None, legs=True):
        _Belt0.__init__(s, x0, x1, z, w, parent, legs); al = M('a9aeb4', .32, .9); L = x1-x0
        for m in s.m: paint(m, M('121316', .5))
        for q in (-1, 1):
            box(((x0+x1)/2, q*(w/2+.0675), z-.02), (L, .004, .012), M('22252a', .5), .001, parent=s.root)
            for i in range(int(L/.3)): cyl((x0+.15+i*.3, q*(w/2+.066), z-.075), .008, .005, al, (math.pi/2, 0, 0), s.root, n=6)
        if legs:
            for x in (x0+.15, x1-.15):
                box((x, 0, .2), (.04, w+.02, .04), al, .004, parent=s.root)
                for q in (-1, 1): cyl((x, q*(w/2+.03), .012), .035, .024, M('1c1e21', .6), parent=s.root, bev=.004)
sets.Belt = Belt
# ---- scanner: same machine, plus panel joints, screws, vents, stainless trim, control panel, warning plate
_Sc0 = sets.Scanner
def decal(f, emi=0.):
    k = ('decal', f, emi)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new(f); m.use_nodes = True; t = m.node_tree; p = t.nodes['Principled BSDF']; i = _n1(t, 'TexImage'); i.image = bpy.data.images.load(HERE+'/'+f, check_existing=True); i.extension = 'CLIP'; t.links.new(i.outputs[0], p.inputs['Base Color']); t.links.new(i.outputs[1], p.inputs['Alpha']); p.inputs['Roughness'].default_value = .35; m.surface_render_method = 'BLENDED'
    if emi: t.links.new(i.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = emi
    _mats[k] = m; return m
def quad(pts, mt, parent=None):
    """picture on a patch of points (rows from the bottom up, left to right)"""
    ny, nx = len(pts), len(pts[0]); me = bpy.data.meshes.new('q'); me.from_pydata([p for r_ in pts for p in r_], [], [(j*nx+i, j*nx+i+1, (j+1)*nx+i+1, (j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]); u = me.uv_layers.new(name='uv')
    for l in me.loops: v_ = l.vertex_index; u.data[l.index].uv = (v_ % nx/(nx-1), v_//nx/(ny-1))
    me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); me.materials.append(mt); return noshadow(link(bpy.data.objects.new('q', me), parent))
def badge(p, w, y, parent, col='f2f5f8'):
    """channel mark on a machine: dark plate with the three nuts, name beside it. p = left edge, middle height; faces -y"""
    x, z = p; box((x+w/2, y, z), (w, .004, w), M('0d1422', .3), .0015, parent=parent); quad([[(x+w*(.04+.92*i), y-.0032, z-w*.46+w*.92*k_) for i in (0, 1)] for k_ in (0, 1)], decal('logo.png', .25), parent)
    h = w*.92; L_ = h*1946/400; x0 = x+w*1.16; quad([[(x0+L_*i, y-.0032, z-h/2+h*k_) for i in (0, 1)] for k_ in (0, 1)], decal('logo_word_w.png'), parent)
class Scanner(_Sc0):
    def __init__(s, parent=None, accent='2c6fb5'):
        _Sc0.__init__(s, parent, accent); r = s.root; gap = M('14161a', .7); al = M('b0b4b9', .3, .9); f = s.front; y = -.5025
        for x in (-.2, .21): box((x, y+.0015, .98), (.004, .004, .9), gap, 0, parent=f)
        for x in (-.585, -.225, -.175, .185, .235, .585):
            for z in (.57, 1.39): cyl((x, y-.001, z), .0065, .004, al, (math.pi/2, 0, 0), f, n=16); box((x, y-.0035, z), (.008, .001, .0014), gap, 0, (0, .6, 0), f)
        for i in range(11): box((.41, y-.0005, .66+i*.021), (.24, .004, .009), gap, .001, parent=f)
        box((-.39, y-.002, .93), (.1, .006, .16), M('2a2d32', .4), .006, parent=f); cyl((-.39, y-.012, .965), .02, .02, M('b01c17', .35), (math.pi/2, 0, 0), f, bev=.004); cyl((-.39, y-.005, .965), .03, .006, M('d8b21e', .4), (math.pi/2, 0, 0), f)
        for i, c in enumerate(('1e7a3a', 'c9a21e', '9aa0a6')): cyl((-.415+i*.025, y-.008, .9), .007, .008, M(c, .3), (math.pi/2, 0, 0), f, bev=.0015)
        box((0.0, y-.0015, .93), (.13, .003, .11), M('d9b51f', .45), .001, parent=f); lathe([(0, 0), (.006, 0)], gap, (0, y-.0035, .94), (math.pi/2, 0, 0), f)
        for i in range(3): lathe([(.0095, 0), (.03, 0)], gap, (0, y-.0035, .94), (math.pi/2, 0, 0), f, a0=math.radians(60+i*120), a1=math.radians(120+i*120), n=8)
        box((0, y-.0035, .892), (.1, .0006, .012), gap, 0, parent=f)
        box((0, -.503, .075), (1.2, .004, .09), al, .001, parent=r); badge((-.6, 1.2), .118, -.5085, f)
        for q in (-1, 1):
            for yy in (-.392, .392): box((q*1.152, yy*1.0, .95), (.008, .044, .5), al, .002, parent=s.hf if yy < 0 else s.hoods)
            box((q*1.152, 0, 1.2), (.008, .8, .044), al, .002, parent=s.ht)
            for x in (.7, 1.06):
                for z in (.74, 1.15): cyl((q*x, -.391, z), .006, .004, al, (math.pi/2, 0, 0), s.hf, n=16)
        for x, e in s.cur:
            for c in e.children: paint(c, M('202327', .6))
        tube([(-.62, -.42, .1), (-.62, .42, .1)], .006, gap, r)
sets.Scanner = Scanner
# ---- hall: daylight glass wall, slatted ceiling with light lines, wall panels, signs
def hall_shell():
    fl = FLOORM(); ob(mesh('flr', lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=30)), fl); H = 5.2; Y = 9.; fr = M('3a3f45', .4, .8); wl = M('8f8a80', .7); wd = M('8a6a4c', .55)
    noshadow(box((0, Y, .2), (60, .3, .4), M('8d9196', .5), .01)); noshadow(box((0, Y, H-.3), (60, .3, .6), wl, .01))
    for i in range(-14, 15): noshadow(box((i*2.1, Y, H/2), (.07, .16, H), fr, .008))
    for z in (1.1, 3.1): noshadow(box((0, Y, z), (60, .1, .06), fr, .006))
    noshadow(ob(mesh('glass', lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=30)), kit.M('cfe3ec', .05, a=.12), (0, Y-.02, H/2), (math.pi/2, 0, 0), s=(1, .1, 1)))
    noshadow(box((0, 0, H+.35), (60, 30, .1), M('4b4e52', .8), 0))
    for i in range(-60, 61): noshadow(box((i*.42, -2, H), (.05, 24, .16), M('c9c4ba', .6), 0))
    for y in (-7, -3.4, .2, 3.8, 7.2): noshadow(box((0, y, H-.12), (56, .16, .05), kit.M('fff6e8', .5, emi=6), .01))
    for x in (-26, 26): noshadow(box((x, 0, H/2), (.3, 30, H), wl, 0))
    noshadow(box((0, -13, H/2), (60, .3, H), wl, 0))
    for i in range(-3, 4): q = noshadow(cyl((i*8+4, 6.4, H/2), .3, H, M('9a978f', .5), n=48)); noshadow(cyl((i*8+4, 6.4, .12), .32, .24, fr, n=48))
    ob(mesh('apr', lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=400)), M('54585b', .9), (0, 412, -3.5)); noshadow(plane((2, 48, .4), 1., livery='8c2f26')).rotation_euler.z = math.pi
    q = plane((-42, 70, .4), 1., livery='2c4f80'); q.rotation_euler.z = math.pi
    for i in range(9): ball((-180+i*45, 330, -12), 30, '8b9ba0', s=(1.9, .5, .8+.25*(i % 3)))
sets.hall_shell = hall_shell
# ---------------------------------------------------------------- what is in the bag, modelled properly
_items0 = sets.items
def cloth(c, i):
    from stage import pbr
    return pbr(('cotton_jersey', 'waffle_pique_cotton', 'knitted_fleece', 'rough_linen')[i % 4], .22, c, obj=True, bump=1.3)
def folded(p, s, c, parent, n=3, seed=0, rz=0):
    """a pile of folded garments: every layer sags, bulges at the fold and shows its stacked edges"""
    e = empty(p, parent); e.rotation_euler.z = rz; h = s[2]/n
    for i in range(n):
        cc = c[i % len(c)]; 
        def f(bm, i=i):
            nx, ny, nz = 34, 26, 6; hx, hy, hz = s[0]/2-.003*((i*7) % 3), s[1]/2-.002*((i*5) % 3), h/2; r = hz*.98
            bmesh.ops.create_cube(bm, size=2); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=15, use_grid_fill=True)
            for v_ in bm.verts:
                x, y, z = v_.co; P = Vector((x*hx, y*hy, z*hz)); q = Vector((clamp(P.x, -hx+r, hx-r), clamp(P.y, -hy+r, hy-r), 0)); d = P-q; d = d.normalized()*r if d.length > 1e-6 else d
                if abs(z) > .99 and abs(P.x) < hx-r and abs(P.y) < hy-r: d = Vector((0, 0, math.copysign(hz, z)))
                P = q+d; k = noise.noise(Vector((P.x*17+seed*3+i, P.y*17, i*2.)))*.0042+noise.noise(Vector((P.x*45+i*5, P.y*30+seed, 3)))*.0016; P.z += k; P.x += .004*noise.noise(Vector((P.y*22, i*3.1, seed))); P.y += .004*noise.noise(Vector((P.x*22, i*2.3, seed+5)))
                edge = min(hx-abs(P.x), hy-abs(P.y)); 
                if edge < r*.9 and x < .99: P.z += .0012*math.sin(z*7)
                v_.co = P
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        ob(mesh(('fold', s, i, seed, n), f), cloth(cc, i+seed), (0, 0, -s[2]/2+h*(i+.5)), (0, 0, .03*((i*3+seed) % 3-1)), e)
    return e
def sneaker(p, parent, c='d9d6cf', c2='2f4a63', rz=0, side=1):
    """trainer: lofted upper with toe cap, padded collar, laces, foam midsole and dark outsole. 27 cm, toe towards +x"""
    e = empty(p, parent); e.rotation_euler.z = rz; N, K = 40, 28
    def wid(u): return .036+.012*math.exp(-((u-.72)/.17)**2)-.006*math.exp(-((u-.38)/.15)**2)
    def cen(u): return side*(.010*math.sin(math.pi*u)-.004)
    def end(u): return math.sqrt(max(0, 1-(max(0, .10-u)/.10)**2))*math.sqrt(max(0, 1-(max(0, u-.82)/.18)**2))
    def top(u): return float(np_interp(u, [0, .06, .2, .33, .5, .68, .82, .94, 1], [.068, .078, .070, .078, .068, .046, .034, .027, .012]))
    def upper(bm):
        R_ = []
        for i in range(N+1):
            u = i/N; w = max(.003, wid(u)*end(u)); T = top(u); op = clamp((.36-u)/.05) if u < .4 else 0; row = []
            for j in range(K+1):
                a = math.pi*j/K; y = math.cos(a); z = math.sin(a)**.62; yy = w*math.copysign(abs(y)**.8, y); zz = .018+(T-.018)*z
                if op > 0 and abs(y) < .55: zz -= op*.044*(1-(abs(y)/.55)**4)*(1 if u > .045 else 0)
                row.append(bm.verts.new((-.135+.27*u, cen(u)+yy, zz)))
            R_.append(row)
        for i in range(N):
            for j in range(K): bm.faces.new([R_[i][j], R_[i+1][j], R_[i+1][j+1], R_[i][j+1]])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob(mesh(('snk', side), upper), M(c, .78), parent=e)
    def sole(z0, z1, g):
        def f(bm):
            rows = []
            for z, k in ((z0, .94), ((z0+z1)/2, 1.03), (z1, 1.)):
                rows.append([bm.verts.new((-.135+.27*u+(-.004 if u == 0 else .004 if u == 1 else 0), cen(u)+q*max(.004, wid(u)*end(u))*1.07*k*g, z+.008*max(0, u-.75)**1.*(1 if z == z0 else .6)/.25)) for q, us in ((1, [i/30 for i in range(31)]), (-1, [i/30 for i in range(30, -1, -1)])) for u in us])
            n = len(rows[0])
            for a in range(2):
                for j in range(n): bm.faces.new([rows[a][j], rows[a][(j+1) % n], rows[a+1][(j+1) % n], rows[a+1][j]])
            bm.faces.new(rows[0][::-1]); bm.faces.new(rows[2]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = mesh(('sole', z0, side), f)
        if not me.get('sm'): me['sm'] = 1; me.set_sharp_from_angle(angle=math.radians(40))
        return me
    ball((-.135+.27*.2, cen(.2), .036), 1, M('26282c', .9), e, (.05, .027, .006))
    ob(sole(0, .024, 1), M('e6e3dc', .6), parent=e); ob(sole(-.003, .004, .99), M('1d1e20', .7), parent=e)
    for i in range(6):                                                                     # laces and eyelets over the tongue
        u = .40+.055*i; x = -.135+.27*u; t = top(u)+.0035; w = .017+.002*(5-i)
        tube([(x-.004, cen(u)-w, t-.007), (x, cen(u)-w*.5, t), (x+.004, cen(u)+w*.4, t+.001), (x+.008, cen(u)+w, t-.007)], .0021, M('f0eee8', .8), e); 
        for q in (-1, 1): cyl((x, cen(u)+q*(w+.002), t-.0085), .003, .002, M('8d9298', .3, .9), (q*-.7, 0, 0), e, n=12)
    for q in (-1, 1): tube([(-.135+.27*u, cen(u)+q*wid(u)*1.015, .024+.026*math.sin((u-.3)/.36*math.pi)**1.) for u in [.3+.36*i/12 for i in range(13)]], .0028, M(c2, .5), e)
    tube([(-.135+.27*(.2+.16*math.cos(a)), cen(.2)+.021*math.sin(a), .0765+.006*math.cos(a*1)) for a in [i*2*math.pi/20 for i in range(20)]], .0055, M(c2, .85), e, True)
    return e
import numpy as _np
np_interp = _np.interp
def GLASSY(c, a=.35, rough=.05):
    k = ('glassy', c, a)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*srgb(c), 1); p.inputs['Roughness'].default_value = rough; p.inputs['Alpha'].default_value = a; p.inputs['Coat Weight'].default_value = 1; p.inputs['Coat Roughness'].default_value = .03; m.surface_render_method = 'BLENDED'; m.show_transparent_back = False; _mats[k] = m; return m
def wedge_cheese(parent=None):
    e = empty((0, 0, 0), parent); cm = M('d8b45a', .42); cm = cm.copy(); q = cm.node_tree.nodes['Principled BSDF']; q.inputs['Subsurface Weight'].default_value = .35; q.inputs['Subsurface Radius'].default_value = (.012, .007, .002); q.inputs['Subsurface Scale'].default_value = 1
    def wedge(bm):
        P = [(-.058, -.047), (.068, 0), (-.058, .047)]; lo = [bm.verts.new((*a, -.03)) for a in P]; hi = [bm.verts.new((*a, .03)) for a in P]; bm.faces.new(lo[::-1]); bm.faces.new(hi); [bm.faces.new([lo[i], lo[(i+1) % 3], hi[(i+1) % 3], hi[i]]) for i in range(3)]; bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.0025, segments=3, affect='EDGES', profile=.5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    w = ob(mesh('wedge', wedge), cm, parent=e); hole = bpy.data.collections.new('holes')
    for i, (x, y, z, rr) in enumerate([(-.034, -.022, .031, .0085), (.008, .003, .033, .0075), (-.036, .024, .032, .0065), (-.012, -.006, .034, .006), (.034, -.002, .031, .005), (.0, -.029, .008, .0095), (-.03, -.040, -.008, .008), (.03, -.016, -.012, .0065), (-.045, -.043, .016, .0055), (.012, -.023, -.018, .005), (.0, .03, .0, .009), (-.03, .04, .012, .007)]):
        h_ = bpy.data.objects.new('h', mesh(('ball', 20), lambda bm: None)) if ('ball', 20) in kit._me else ball((0, 0, 0), 1, cm); 
        if h_.name not in hole.objects: hole.objects.link(h_)
        for c_ in list(h_.users_collection):
            if c_ != hole: c_.objects.unlink(h_)
        h_.parent = e; h_.location = (x, y, z); h_.scale = (rr,)*3; h_.hide_render = True
    b_ = w.modifiers.new('b', 'BOOLEAN'); b_.operand_type = 'COLLECTION'; b_.collection = hole; b_.solver = 'EXACT'; b_.operation = 'DIFFERENCE'; bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(w.evaluated_get(bpy.context.evaluated_depsgraph_get())); w.modifiers.clear(); w.data = me; me.materials.clear(); me.materials.append(cm); me.set_sharp_from_angle(angle=math.radians(38)); [bpy.data.objects.remove(h_) for h_ in list(hole.objects)]; w.material_slots[0].link = 'DATA'
    box((-.0605, 0, 0), (.003, .093, .06), M('a8702c', .5), .001, parent=e)
    return e
def items(xr=False, parent=None):
    if xr: return _items0(True, parent)
    D = {}
    def g(n, p, rz=0): e = empty(p, parent); e.rotation_euler.z = rz; D[n] = e; return e
    al = M('9b9fa4', .42, .5); bk = M('1a1b1e', .4); lp = M('74787d', .36)
    e = g('laptop', (-.03, .035, .064)); box((0, 0, .0045), (.325, .225, .008), lp, .0038, parent=e, seg=4); box((0, 0, -.004), (.325, .225, .0075), lp, .0036, parent=e, seg=4); box((0, 0, .0002), (.321, .221, .002), bk, 0, parent=e); lathe([(0, 0), (.016, 0)], M('a9adb2', .15), (0, 0, .0087), parent=e, n=40)
    for x in (-.1, .1): cyl((x, .111, 0), .004, .05, bk, (0, math.pi/2, 0), e)
    e = g('shoes', (.112, -.07, -.09), .05); sneaker((0, -.048, 0), e, side=1); sneaker((0, .05, 0), e, side=-1)
    e = g('clothes', (-.14, .075, -.045)); folded((0, 0, 0), (.205, .155, .118), ['31506e', 'c9c2b4', '55655a', '8d9aa6'], e, 5, 1)
    e = g('bottle', (-.135, -.112, -.02)); r = (0, math.pi/2, 0); pr = [(0, -.1), (.024, -.1), (.031, -.094), (.033, -.085), (.033, -.06), (.0315, -.055), (.033, -.05), (.033, .02), (.0315, .025), (.033, .03), (.031, .048), (.022, .066), (.0135, .076), (.0125, .09)]
    lathe(pr, GLASSY('cfe6f2', .30), rot=r, parent=e, n=48); lathe([(0, -.097), (.030, -.092), (.0315, -.06), (.0315, .03), (.0295, .046), (.012, .07), (0, .07)], GLASSY('9fc6dc', .35), rot=r, parent=e, n=48); lathe([(.0336, -.045), (.0336, .015)], M('2f6f9f', .45), rot=r, parent=e, n=48); lathe([(.0338, -.02), (.0338, -.006)], M('e9ecee', .45), rot=r, parent=e, n=48)
    cyl((.098, 0, 0), .0155, .018, M('e8eaec', .4), r, e, bev=.002); [box((.098, .0156*math.cos(a), .0156*math.sin(a)), (.015, .0012, .0012), M('d5d8db', .4), 0, parent=e) for a in [i*2*math.pi/28 for i in range(28)]]
    e = g('cheese', (.135, .115, -.05), -.12); wedge_cheese(e)
    e = g('keys', (.215, .128, .05)); st = M('b9bdc2', .28, .9); br = M('b08d45', .3, .9); tube([(.017*math.cos(a*.4), .017*math.sin(a*.4), 0) for a in range(16)], .0016, st, e, True)
    for i, a in enumerate((.2, 1.0, -.7)):
        k = empty((0, 0, 0), e); k.rotation_euler.z = a; mt = br if i == 1 else st; lathe([(.005, -.0012), (.0125, -.0012), (.0125, .0012), (.005, .0012)], mt, (-.03, 0, 0), parent=k, n=28); box((-.062, 0, 0), (.042, .0075, .0022), mt, .0006, parent=k)
        for j in range(4): box((-.066-.0045*j, .0045, 0), (.0025, .003+.001*(j % 2), .0022), mt, 0, parent=k)
    e = g('book', (.17, .02, .02), .05); cv = M('4d1f2b', .6); box((0, 0, .0115), (.15, .1, .0025), cv, .001, parent=e); box((0, 0, -.0115), (.15, .1, .0025), cv, .001, parent=e); box((0, .0495, 0), (.15, .0025, .024), cv, .001, parent=e); box((.0, -.001, 0), (.145, .095, .0205), M('ddd5c2', .85), 0, parent=e)
    for i in range(9): box((0, -.0487, -.009+i*.00225), (.145, .0004, .0005), M('b8ae98', .85), 0, parent=e)
    box((0, 0, .0129), (.075, .035, .0004), M('b99a55', .35, .8), 0, parent=e)
    e = g('phone', (.03, -.125, .06), .15); box((0, 0, 0), (.148, .072, .0082), M('3a3d42', .3, .8), .0038, parent=e, seg=4); box((0, 0, .0036), (.144, .068, .0018), GLOSS('07080a'), .0008, parent=e, seg=3)
    e = g('cable', (-.02, -.055, .055)); tube([((.018+.004*math.sin(a*.9))*math.cos(a*.5)*1.5, (.018+.004*math.cos(a*.7))*math.sin(a*.5), a*.0004) for a in range(40)], .0019, M('e9e9e6', .5), e); box((.045, .01, 0), (.03, .028, .022), M('ececea', .4), .004, parent=e, seg=3)
    return D
def GLOSS(c):
    k = ('gloss', c)
    if k not in _mats: m = bpy.data.materials.new(str(k)); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*srgb(c), 1); p.inputs['Roughness'].default_value = .06; _mats[k] = m
    return _mats[k]
sets.items = items
# ---- open case: ribbed shells outside, fabric lining, zip flange, straps
_BagR = Bag
class Bag(_BagR):
    def __init__(s, parent=None, col='c9402f', full=False, ghostly=False):
        if not full: _BagR.__init__(s, parent, col, False, ghostly); return
        s.root = empty((0, 0, 0), parent); s.c = col; s.rb = []; s.base = b = empty((0, 0, 0), s.root); s.lid = l = empty((0, .185, 0), s.root); mt = SHELL({'c9402f': '7d1512'}.get(col, col)); ln = M('2b2d32', .92); zp = M('121315', .8); bl = M('17181b', .45); al = M('b4b8bd', .28, .9)
        s.sh = [ob(shellmesh(.55, .37, .103, -1), mt, (0, 0, -.004), parent=b), ob(shellmesh(.55, .37, .103, 1), mt, (0, -.185, .004), parent=l)]
        for par, oy, q in ((b, 0, -1), (l, -.185, 1)):
            ob(shellmesh(.55, .37, .103, int(q)), ln, (0, oy, q*.003), parent=par, s=(.972, .96, .95))
            tube([(sx*(.224)+.047*math.cos(a), oy+sy*(.134)+.047*math.sin(a), q*.003) for sx, sy, a0_ in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for a in [math.radians(a0_+15*i) for i in range(7)]], .0058, zp, par, True)
        for x in (-.12, .12): box((x, -.185, .0955), (.03, .28, .002), M('1c1d20', .85), 0, parent=l)
        box((0, -.185, .0955), (.27, .026, .003), M('1c1d20', .85), 0, parent=l); box((0, -.185, .094), (.045, .034, .008), bl, .003, parent=l)
        tube([(.27, -.07, -.03), (.302, -.07, -.03), (.31, -.055, -.03), (.31, .055, -.03), (.302, .07, -.03), (.27, .07, -.03)], .0085, bl, b)
        for q in (-1, 1):
            box((-.277, q*.135, -.062), (.02, .05, .046), bl, .008, parent=b, seg=3); box((-.277, -.185+q*.135, .062), (.02, .05, .046), bl, .008, parent=l, seg=3)
            for d in (-.011, .011): cyl((-.302, q*.135+d, -.062), .022, .012, M('24262a', .55), (math.pi/2, 0, 0), b, bev=.003); cyl((-.302, -.185+q*.135+d, .062), .022, .012, M('24262a', .55), (math.pi/2, 0, 0), l, bev=.003)
        s.it = items(False, s.root)
    def open(s, k):
        r = _BagR.open(s, k)
        if hasattr(s, 'it'):          # every frame sets its own state, so any frame can be rendered alone
            for n_, v_ in s.it.items():
                if k < .14: hide(v_, True)
                elif n_ in ('clothes', 'shoes', 'bottle', 'cheese', 'phone'): hide(v_, False)
        return r
sets.Bag = Bag
