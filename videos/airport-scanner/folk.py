"""People: Microsoft Rocketbox avatars (MIT) with photo-made skin and clothes, moved by the same poses as before."""
import json as _json
import human, kit, sets
from human import *
from human import JN, JI
from real import _n1
PP = HERE+'/assets_ph/people/'; _bodies = {}
GUARD = ['Security_Female_01', 'Security_Male_01']
CAST = ['Male_Adult_07', 'Female_Adult_09', 'Male_Adult_13', 'Male_Adult_02', 'Female_Adult_04', 'Male_Adult_12', 'Female_Adult_08', 'Male_Adult_14', 'Business_Male_02', 'Female_Adult_01', 'Male_Adult_08', 'Business_Female_02', 'Male_Adult_20', 'Business_Male_06']
def _pm(n, i, name, tx):
    m = bpy.data.materials.new(f'{n}_{name}'); m.use_nodes = True; t = m.node_tree; p = t.nodes['Principled BSDF']; L = t.links.new; head = 'head' in name
    def img(k, cs):
        if f'{i}_{k}' not in tx: return None
        q = _n1(t, 'TexImage'); q.image = bpy.data.images.load(PP+tx[f'{i}_{k}'], check_existing=True); q.image.colorspace_settings.name = cs; return q
    c, nr, sp = img('color', 'sRGB'), img('normal', 'Non-Color'), img('specular', 'Non-Color')
    if c:
        L(c.outputs[0], p.inputs['Base Color'])
        if tx[f'{i}_color'].endswith('.png'): L(c.outputs[1], p.inputs['Alpha']); m.surface_render_method = 'DITHERED'; m.use_transparent_shadow = True
    if nr: b = _n1(t, 'NormalMap'); b.inputs[0].default_value = .9; L(nr.outputs[0], b.inputs[1]); L(b.outputs[0], p.inputs['Normal'])
    if sp: r = _n1(t, 'MapRange'); r.inputs['From Max'].default_value = .6; r.inputs['To Min'].default_value = .8 if head else .92; r.inputs['To Max'].default_value = .4 if head else .5; L(sp.outputs[0], r.inputs[0]); L(r.outputs[0], p.inputs['Roughness'])
    else: p.inputs['Roughness'].default_value = .65
    p.inputs['Specular IOR Level'].default_value = .4
    if head and c: p.inputs['Subsurface Weight'].default_value = .12; p.inputs['Subsurface Radius'].default_value = (.01, .004, .002); p.inputs['Subsurface Scale'].default_value = 1
    return m
def body(n):
    if n not in _bodies:
        z = np.load(PP+n+'.npz'); I = _json.loads(str(z['info'])); mt = [_pm(n, i, x, I['tex']) for i, x in enumerate(I['mats'])]; keep = ~np.isin(z['M'], [i for i, x in enumerate(I['mats']) if 'pistol' in x]); _bodies[n] = (z['V'], z['W'], z['F'][keep], z['U'][keep], z['M'][keep], {k[2:]: z[k] for k in z.files if k[:2] == 'J_'}, mt)
    return _bodies[n]
class _P: pass
_HP = human.Person
class Person(_HP):
    def __init__(s, k=0, p=(0, 0, 0), yaw=0, officer=False, parent=None, dress=None, hat=False, beard=False, h=1., who=None):
        s.who = who or (GUARD[k % 2] if officer else CAST[k % len(CAST)]); V, W_, F, U, Mi, J, mt = body(s.who); s.root = empty(p, parent); s.root.rotation_euler.z = yaw; s.h = h; s.root.scale = (h,)*3; r = s.root
        s.hip = empty((0, 0, .92), r); s.sp = empty((0, 0, 0), s.hip); s.neck = empty((0, 0, .57), s.sp); s.head = empty((0, 0, .1), s.neck); s.sh = []; s.el = []; s.th = []; s.kn = []
        for q in (-1, 1): a = empty((0, q*.195, .49), s.sp); s.sh.append(a); s.el.append(empty((0, 0, -.27), a)); t = empty((0, q*.088, -.04), s.hip); s.th.append(t); s.kn.append(empty((0, 0, -.42), t))
        s.J = J; me = bpy.data.meshes.new('folk'); me.from_pydata(V.tolist(), [], F.tolist()); [me.materials.append(m) for m in mt]; me.polygons.foreach_set('use_smooth', [True]*len(F)); me.polygons.foreach_set('material_index', Mi); me.uv_layers.new(name='uv').data.foreach_set('uv', U.ravel()); me.update()
        q = _P(); q.v, q.w, q.me = V, W_, me; q.o = link(bpy.data.objects.new('folk', me), r); s.parts = [q]; s._k = None; s.pose()
    def grab(s, R=None, L=None, k=1., look=None):
        """put the palms on world points (right, left); k = how far along the reach. Elbows bend down and out"""
        bpy.context.view_layer.update(); I = s.root.matrix_world.inverted(); Rs = s.sp.rotation_euler.to_matrix(); H = s.J['hip']+np.array([0, 0, s.hip.location.z-.92])
        for i, (q, T) in enumerate((('r', R), ('l', L))):
            if T is None: continue
            P = Vector((H+np.array(Rs)@(s.J['sh_'+q]-s.J['hip'])).tolist()); a = float(np.linalg.norm(s.J['el_'+q]-s.J['sh_'+q])); b = float(np.linalg.norm(s.J['wr_'+q]-s.J['el_'+q])); T = I@Vector(T); d0 = (T-P).normalized(); T = T-d0*.085; d = T-P; D = min(d.length, (a+b)*.995); d = d.normalized()
            down = Vector((-.15, -.45 if q == 'r' else .45, -1)); n = down-d*down.dot(d); n.normalize(); c = (a*a+D*D-b*b)/(2*a*D); h_ = math.sqrt(max(0, 1-c*c)); u = d*c+n*h_; E_ = P+u*a; w = (P+d*D-E_).normalized()
            md = n.cross(d)*(1 if q == 'l' else -1)                  # thumb: up at the shoulder, turned in at the hand, so the palm lies down
            def fr(z_, g): x = -n*math.cos(g)+md*math.sin(g); x = (x-z_*x.dot(z_)).normalized(); y_ = (-z_).cross(x).normalized(); return Matrix((x, y_, -z_)).transposed()      # arm points along -z
            Ru, Rl = fr(u, .25), fr(w, 1.3); A = Rs.inverted()@Ru; B = Ru.inverted()@Rl; e0, e1 = s.sh[i].rotation_euler.to_quaternion(), s.el[i].rotation_euler.to_quaternion(); s.sh[i].rotation_euler = e0.slerp(A.to_quaternion(), k).to_euler(); s.el[i].rotation_euler = e1.slerp(B.to_quaternion(), k).to_euler()
        s._k = None; s.skin(); return s
    def pose(s, kind='stand', ph=0., look=0., k=1.):
        _HP.pose(s, kind, ph, look, k)
        if kind == 'up' and hasattr(s, 'parts'):
            for i, q in ((0, -1), (1, 1)): s.sh[i].rotation_euler = (q*2.62, .1, 0); s.el[i].rotation_euler = (q*.42, 0, 0)
            s.skin()
        return s
    def hand(s, i):
        """where the palm is now, in the scene (0 right, 1 left)"""
        q = 'rl'[i]; f = JI['hand_'+q]; w = s.parts[0].w[:, f] > .9; v = np.empty(len(w)*3, 'f4'); s.parts[0].me.vertices.foreach_get('co', v); bpy.context.view_layer.update(); return s.root.matrix_world@Vector(v.reshape(-1, 3)[w].mean(0).tolist())
sets.Person = kit.Person2 = human.Person = Person; human.HAIRS.clear()
