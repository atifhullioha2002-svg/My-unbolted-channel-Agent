"""Small Blender kit: materials, rounded shapes, people, cameras, overlay calls. Metres, z up, x = belt direction."""
import bpy, bmesh, math, json, os, sys, random
from mathutils import Vector, Matrix, Euler
from bpy_extras.object_utils import world_to_camera_view
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30; LEAD = 2.2
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; R = sc.render
R.engine = 'BLENDER_EEVEE_NEXT'; R.resolution_x = int(os.environ.get('RX', 1600)); R.resolution_y = int(os.environ.get('RY', 900))
R.image_settings.file_format = 'JPEG'; R.image_settings.quality = 96
sc.eevee.taa_render_samples = int(os.environ.get('SPP', 8)); sc.eevee.use_shadows = True; sc.eevee.use_raytracing = False
sc.eevee.fast_gi_method = 'AMBIENT_OCCLUSION_ONLY'; sc.eevee.shadow_ray_count = 1; sc.eevee.shadow_step_count = 1; sc.eevee.shadow_resolution_scale = .5; W0 = 0
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - High Contrast'
def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c)
# ---- world: soft gradient sky + sun
W = bpy.data.worlds.new('W'); sc.world = W; W.use_nodes = True; _n = W.node_tree; _n.nodes.clear()
_tc = _n.nodes.new('ShaderNodeTexCoord'); _sp = _n.nodes.new('ShaderNodeSeparateXYZ'); SKY = _n.nodes.new('ShaderNodeValToRGB')
BG = _n.nodes.new('ShaderNodeBackground'); _o = _n.nodes.new('ShaderNodeOutputWorld')
_n.links.new(_tc.outputs['Generated'], _sp.inputs[0]); _n.links.new(_sp.outputs[2], SKY.inputs[0]); _n.links.new(SKY.outputs[0], BG.inputs[0]); _n.links.new(BG.outputs[0], _o.inputs[0])
SKY.color_ramp.elements.new(.35); W.sun_threshold = 0
_sd = bpy.data.lights.new('sun', 'SUN'); SUN = bpy.data.objects.new('sun', _sd); sc.collection.objects.link(SUN); _sd.angle = math.radians(3); _sd.use_shadow_jitter = False
def light(d=(-.55, -.6, .75), e=4.2, col='ffeeda', amb=.62, sky=('e6ebef', 'bcd5ea', '8fb4d6'), exp=0.):
    v = -Vector(d).normalized(); SUN.rotation_euler = v.to_track_quat('-Z', 'Y').to_euler(); _sd.energy = e; _sd.color = srgb(col)
    for i, c in enumerate(sky): SKY.color_ramp.elements[i].color = (*srgb(c), 1)
    BG.inputs[1].default_value = amb; sc.view_settings.exposure = exp
# ---- worlds are collections; only the ones a shot asks for are rendered
COL = {}; _cur = [sc.collection]
class world:
    def __init__(s, n): s.n = n
    def __enter__(s):
        if s.n not in COL: c = bpy.data.collections.new(s.n); sc.collection.children.link(c); COL[s.n] = c
        _cur.append(COL[s.n]); return COL[s.n]
    def __exit__(s, *a): _cur.pop()
BUILD = {}; EXTRA = []
def use(*names):
    for n in names:
        if n not in COL: BUILD[n]()
    for k, c in COL.items():
        h = k not in names
        if c.hide_render != h: c.hide_render = h
def link(o, parent=None):
    _cur[-1].objects.link(o)
    if parent is not None: o.parent = parent
    return o
def empty(p=(0, 0, 0), parent=None):
    o = bpy.data.objects.new('e', None); o.location = p; return link(o, parent)
# ---- materials
_mats = {}
def M(c, rough=.5, metal=0., emi=0., a=1., spec=.4):
    k = (c, rough, metal, emi, a, spec)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; s = srgb(c)
    p.inputs['Base Color'].default_value = (*s, 1); p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal; p.inputs['Specular IOR Level'].default_value = spec
    if emi:
        if max(s)-min(s) > .55: s = tuple((x*.55 if x < max(s) else x) for x in s); emi = min(emi, .95); p.inputs['Base Color'].default_value = tuple(x*.25 for x in s)+(1,)
        p.inputs['Emission Color'].default_value = (*s, 1); p.inputs['Emission Strength'].default_value = emi
    if a < 1: p.inputs['Alpha'].default_value = a; m.surface_render_method = 'BLENDED'; m.show_transparent_back = False
    _mats[k] = m; return m
def XR(c, d=.5):
    """x-ray picture paint: multiplies the light behind it, darker towards the edges, no light of its own"""
    k = ('xr', c, d)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); s = srgb(c)
    tr = t.nodes.new('ShaderNodeBsdfTransparent'); lw = t.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35
    mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['A'].default_value = tuple(1-(1-x)*d for x in s)+(1,); mx.inputs['B'].default_value = tuple(1-(1-x)*min(1, d*1.7) for x in s)+(1,)
    o = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(lw.outputs['Facing'], mx.inputs['Factor']); t.links.new(mx.outputs['Result'], tr.inputs[0]); t.links.new(tr.outputs[0], o.inputs[0])
    m.surface_render_method = 'BLENDED'; m.show_transparent_back = True; _mats[k] = m; return m
def IMG(path, emi=1.):
    k = ('img', path, emi)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new(path); m.use_nodes = True; t = m.node_tree; t.nodes.clear()
    i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(os.path.join(HERE, path)); e = t.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value = emi
    o = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(i.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs[0]); _mats[k] = m; return m
def TILE(c1, c2, size=1.2, rough=.35, gap=.012):
    k = ('tile', c1, c2, size)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True; t = m.node_tree; p = t.nodes['Principled BSDF']; p.inputs['Roughness'].default_value = rough
    g = t.nodes.new('ShaderNodeNewGeometry'); b = t.nodes.new('ShaderNodeTexBrick'); b.offset = 0; b.inputs['Scale'].default_value = 1; b.inputs['Brick Width'].default_value = size; b.inputs['Row Height'].default_value = size; b.inputs['Mortar Size'].default_value = gap
    b.inputs['Color1'].default_value = b.inputs['Color2'].default_value = (*srgb(c1), 1); b.inputs['Mortar'].default_value = (*srgb(c2), 1)
    t.links.new(g.outputs['Position'], b.inputs['Vector']); t.links.new(b.outputs['Color'], p.inputs['Base Color']); _mats[k] = m; return m
# ---- meshes
_me = {}
def mesh(key, fn, smooth=True):
    if key in _me: return _me[key]
    bm = bmesh.new(); fn(bm); me = bpy.data.meshes.new(str(key)[:50])
    for f in bm.faces: f.smooth = smooth
    bm.normal_update(); bm.to_mesh(me); bm.free(); me.materials.append(None); _me[key] = me; return me
def ob(me, mt, p=(0, 0, 0), rot=(0, 0, 0), parent=None, s=1):
    o = bpy.data.objects.new('o', me); link(o, parent); o.location = p; o.rotation_euler = rot; o.scale = (s, s, s) if not hasattr(s, '__len__') else s
    o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = mt if not isinstance(mt, str) else M(mt); return o
def box(p, s, mt, r=.01, rot=(0, 0, 0), parent=None, seg=2):
    r = min(r, min(s)*.49)
    def f(bm):
        bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=s, verts=bm.verts)
        if r > .0005: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=r, segments=seg, affect='EDGES', profile=.5)
    me = mesh(('box', *[round(x, 4) for x in s], round(r, 4), seg), f)
    if not me.get('sm'): me['sm'] = 1; me.set_sharp_from_angle(angle=math.radians(35))
    return ob(me, mt, p, rot, parent)
def cyl(p, r, h, mt, rot=(0, 0, 0), parent=None, r2=None, n=32, bev=.0):
    def f(bm):
        bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r if r2 is None else r2, depth=h)
        if bev: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if any(len(x.verts) > 4 for x in e.link_faces)], offset=bev, segments=2, affect='EDGES')
    me = mesh(('cyl', round(r, 4), round(h, 4), r2, n, bev), f)
    if not me.get('sm'): me['sm'] = 1; me.set_sharp_from_angle(angle=math.radians(35))
    return ob(me, mt, p, rot, parent)
def ball(p, r, mt, parent=None, s=(1, 1, 1), n=20):
    return ob(mesh(('ball', n), lambda bm: bmesh.ops.create_uvsphere(bm, u_segments=n, v_segments=n//2+2, radius=1)), mt, p, (0, 0, 0), parent, tuple(r*x for x in s))
def lathe(prof, mt, p=(0, 0, 0), rot=(0, 0, 0), parent=None, n=32, s=1, a0=0, a1=2*math.pi):
    full = a1-a0 > 6.28
    def f(bm):
        rows = []
        for i in range(n if full else n+1):
            a = a0+(a1-a0)*i/n; rows.append([bm.verts.new((r*math.cos(a), r*math.sin(a), z)) for r, z in prof])
        for i in range(n):
            A, B = rows[i], rows[(i+1) % len(rows)]
            for j in range(len(prof)-1):
                try: bm.faces.new([A[j], B[j], B[j+1], A[j+1]])
                except ValueError: pass
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = mesh(('lathe', tuple(prof), n, a0, a1), f)
    if not me.get('sm'): me['sm'] = 1; me.set_sharp_from_angle(angle=math.radians(40))
    return ob(me, mt, p, rot, parent, s)
def limb(L, r1, r2, mt, parent, p=(0, 0, 0)):
    pr = [(r1*math.sin(a), r1*math.cos(a)) for a in [i*math.pi/10 for i in range(6)]]+[(r2*math.sin(a), -L+r2*math.cos(a)) for a in [math.pi/2+i*math.pi/10 for i in range(6)]]
    return lathe([(max(0, round(a, 4)), round(b, 4)) for a, b in pr], mt, p, parent=parent, n=16)
def tube(pts, r, mt, parent=None, closed=False):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 3; cu.use_fill_caps = True
    s = cu.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u = closed
    for q, p in zip(s.points, pts): q.co = (*p, 1)
    s.use_smooth = True; o = bpy.data.objects.new('t', cu); cu.materials.append(mt if not isinstance(mt, str) else M(mt)); return link(o, parent)
def poly(pts, mt, parent=None, th=0):
    """flat polygon from 3d points, optionally thickened"""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new(p) for p in pts])
    if th:
        bm.normal_update(); n = f.normal.copy(); e = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=n*th, verts=[v for v in e['geom'] if isinstance(v, bmesh.types.BMVert)])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free(); me.materials.append(None); return ob(me, mt, parent=parent)
def arrow(p, d, L, r, mt, parent=None):
    d = Vector(d).normalized(); h = min(L*.42, r*5)
    o = lathe([(0, 0), (r, 0), (r, round(L-h, 4)), (round(r*2.4, 4), round(L-h, 4)), (0, L)], mt, p, parent=parent, n=20); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return o
def text(s, p, size, mt, rot=(math.pi/2, 0, 0), parent=None, align='CENTER', ext=.002):
    cu = bpy.data.curves.new('tx', 'FONT'); cu.body = s; cu.size = size; cu.align_x = align; cu.align_y = 'CENTER'; cu.extrude = ext
    f = os.path.join(HERE, 'PJS800.ttf'); cu.font = bpy.data.fonts.load(f, check_existing=True); cu.materials.append(mt if not isinstance(mt, str) else M(mt))
    o = bpy.data.objects.new('tx', cu); link(o, parent); o.location = p; o.rotation_euler = rot; return o
def noshadow(o): o.visible_shadow = False; return o
def hide(o, h=True):
    if o.hide_render != h: o.hide_render = h
    for c in o.children: hide(c, h)
def paint(o, mt): o.material_slots[0].material = mt if not isinstance(mt, str) else M(mt)
# ---- people
SKIN = ['e2ab85', '8d5a3b', 'f0c6a4', 'b87a52', 'd99c74', '6b4229']; HAIR = ['2b1d16', '15110f', '7a4b22', '3b2a20', 'b5894a', '1d1714']
TOP = ['3f7fbf', 'd9534f', '3b9d8f', 'e0a63a', '7a5bb0', '5c6b7f', 'c85d8a', '4b8f4e']; BOT = ['2f3a4d', '4a4238', '27303c', '5d6472']
class Person:
    def __init__(s, k=0, p=(0, 0, 0), yaw=0, officer=False, parent=None, dress=None, hat=False, beard=False, h=1.):
        s.root = empty(p, parent); s.root.rotation_euler.z = yaw; s.root.scale = (h, h, h); sk = M(SKIN[k % 6], .55); top = M(dress or ('2f5fa3' if officer else TOP[k % 8]), .8); bot = M('1d2738' if officer else BOT[k % 4], .85); sh = M('17191d', .5)
        s.hip = empty((0, 0, .92), s.root); s.sp = empty((0, 0, 0), s.hip)
        lathe([(0, -.1), (.1, -.09), (.15, -.02), (.148, .06), (.135, .1)], bot, parent=s.hip, s=(.82, 1.12, 1))
        lathe([(.135, .05), (.142, .12), (.158, .3), (.165, .42), (.145, .52), (.09, .575), (.045, .59), (0, .59)], top, parent=s.sp, s=(.78, 1.16, 1))
        s.neck = empty((0, 0, .57), s.sp); cyl((0, 0, .04), .046, .12, sk, parent=s.neck)
        s.head = empty((0, 0, .1), s.neck); ball((.005, 0, .1), .108, sk, s.head, (1.0, .9, 1.16)); ball((.112, 0, .085), .017, sk, s.head)
        for q in (-1, 1): ball((.098, q*.038, .115), .0115, '14161a', s.head, n=8); ball((0, q*.098, .095), .02, sk, s.head, (.7, .5, 1.2), n=8)
        if hat: cyl((0, 0, .17), .17, .012, '6d5a41', parent=s.head); cyl((0, 0, .22), .1, .1, '6d5a41', parent=s.head)
        ball((-.014, 0, .128), .115, HAIR[k % 6], s.head, (1.0, .98, 1.04))
        fm = ball((.036, 0, .078), .104, sk, s.head, (.86, .87, 1.08))
        if k % 3 == 1: ball((-.055, 0, .03), .1, HAIR[k % 6], s.head, (.62, .95, 1.5))
        if beard: ball((.05, 0, .015), .075, '3a2a1d', s.head, (.8, .85, 1.1))
        s.sh = []; s.el = []; s.th = []; s.kn = []
        for q in (-1, 1):
            a = empty((0, q*.195, .49), s.sp); limb(.27, .056, .045, top, a); e = empty((0, 0, -.27), a); limb(.23, .044, .034, top if officer or k % 2 else sk, e); ball((0, 0, -.27), .042, sk, e, (.7, 1, 1.25), n=12); s.sh.append(a); s.el.append(e)
            t = empty((0, q*.088, -.04), s.hip); limb(.42, .082, .058, bot, t); n = empty((0, 0, -.42), t); limb(.4, .057, .042, bot, n); box((.045, 0, -.42), (.25, .095, .085), sh, .035, parent=n); s.th.append(t); s.kn.append(n)
        s.pose()
    def at(s, p, yaw=None): s.root.location = p; s.root.rotation_euler.z = s.root.rotation_euler.z if yaw is None else yaw; return s
    def pose(s, kind='stand', ph=0., look=0., k=1.):
        A = [(.05, .12)]*2; T = [(0, 0)]*2; lean = 0.; hz = .92; out = [.09, .09]
        if kind == 'walk':
            S = math.sin(ph); C = math.cos(ph); T = [(-.48*S, max(0, .75*C)*1.+.08), (.48*S, max(0, -.75*C)+.08)]; A = [(.42*S, .35), (-.42*S, .35)]; hz = .92-.022*abs(S); lean = .04
        elif kind == 'reach': A = [(-1.25*k+.05, .35), (-1.25*k+.05, .35)]; lean = .12*k
        elif kind == 'point': A = [(.05, .15), (-1.45*k, .15)]
        elif kind == 'sit': T = [(-1.52, 1.5)]*2; hz = .5; A = [(-.75, .85), (-.75, .85)]
        elif kind == 'up': A = [(-.25, 2.0), (-.25, 2.0)]; out = [2.25, 2.25]; T = [(0, 0)]*2
        elif kind == 'wipe': A = [(.05, .2), (-1.15+.08*math.sin(ph), .3)]; lean = .16
        elif kind == 'think': A = [(-.45, 2.1), (-.3, 1.5)]
        s.hip.location.z = hz; s.sp.rotation_euler.y = lean; s.neck.rotation_euler = (0, .0, look)
        for i in (0, 1):
            q = -1 if i == 0 else 1; s.sh[i].rotation_euler = (q*out[i], A[i][0], 0); s.el[i].rotation_euler = (0, -A[i][1], 0) if kind != 'up' else (q*1.05, 0, 0); s.th[i].rotation_euler = (q*(.13 if kind == 'up' else .02), T[i][0], 0); s.kn[i].rotation_euler.y = T[i][1]
        return s
# ---- time, camera, overlays
clamp = lambda x, a=0., b=1.: max(a, min(b, x)); lerp = lambda a, b, k: a+(b-a)*k
lin = lambda t, a, b: clamp((t-a)/(b-a))
def sm(t, a, b): x = lin(t, a, b); return x*x*(3-2*x)
WORDS = json.load(open(os.path.join(HERE, 'words.json'))); _al = lambda w: ''.join(c for c in w.lower() if c.isalnum())
def wt(w, after=0.):
    for x, s in WORDS:
        if s+LEAD >= after-.05 and _al(x).startswith(_al(w)): return s+LEAD
    raise KeyError(f'{w} after {after}')
cd = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cd); sc.collection.objects.link(cam); sc.camera = cam; cd.sensor_width = 36; cd.clip_end = 4000; cd.dof.use_dof = False
def look(tx, ty, tz, az, el, d, fov):
    a, e = math.radians(az), math.radians(el); T = Vector((tx, ty, tz)); cam.location = T+d*Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e)))
    cam.rotation_euler = (T-cam.location).to_track_quat('-Z', 'Y').to_euler(); cd.angle = math.radians(fov); cd.clip_start = max(.01, d*.03)
def shot(t, a, b, A, B, ease=.6):
    """camera from A to B over a..b; az 0 looks from -y (front), 90 from +x"""
    k = lin(t, a, b); k = lerp(k, k*k*(3-2*k), ease); look(*[lerp(x, y, k) for x, y in zip(A, B)])
OV = []
def _al2(t, a, b): return sm(t, a, a+.32)*(1-sm(t, b-.32, b))
def _xy(p): q = world_to_camera_view(sc, cam, Vector(p)); return q.x*1920, (1-q.y)*1080, q.z
def wpos(o, p=(0, 0, 0)): bpy.context.view_layer.update(); return o.matrix_world @ Vector(p)
def label(t, s, p, dx, dy, a, b, hold=None):
    """hold: a still point the text box stays with while the dot at p rides on something that moves"""
    a = min(a, b-1.5)            # never so short that it cannot be read
    OV.append(dict(k='label', s=s, p=tuple(p), dx=dx, dy=dy, a=_al2(t, a, b)))
    if hold: OV[-1]['hold'] = tuple(hold)
def card(t, n, sub, note, a, b, x=None, y=70): OV.append(dict(k='card', n=n, sub=sub, note=note, x=x, y=y, a=_al2(t, a, b)))
def tag(t, s, a, b): OV.append(dict(k='tag', s=s, a=_al2(t, min(a, b-1.5), b)))
def note(t, s, a, b): OV.append(dict(k='note', s=s, a=_al2(t, a, b)))
SHOTS = []
def sh(t0):
    def d(f): SHOTS.append((t0, f)); return f
    return d
def finish_overlays():
    bpy.context.view_layer.update(); out = []
    for o in OV:
        if o['a'] <= .01: continue
        if o['k'] == 'label': x, y, z = _xy(o.pop('p')); o['x'], o['y'], o['z'] = round(x, 1), round(y, 1), round(z, 2)
        if 'hold' in o: hx, hy, _ = _xy(o.pop('hold')); o['dx'] = round(o['dx']+hx-x, 1); o['dy'] = round(o['dy']+hy-y, 1)
        out.append(o)
    OV.clear(); return out
