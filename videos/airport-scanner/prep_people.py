"""Microsoft Rocketbox avatars (MIT licence) -> small files for folk.py. Usage: python3.11 prep_people.py NAME ... | all
Needs the sparse clone in /home/user/microsoft/microsoft-rocketbox (see get_people.sh)."""
import bpy, sys, os, glob, math, json, numpy as np
from mathutils import Matrix, Vector
RB = '/home/user/microsoft/microsoft-rocketbox/Assets/Avatars'; H = os.path.dirname(os.path.abspath(__file__)); O = H+'/assets_ph/people'; os.makedirs(O, exist_ok=True)
JN = ['pelvis', 'spine', 'neck', 'head', 'ua_l', 'la_l', 'hand_l', 'ua_r', 'la_r', 'hand_r', 'th_l', 'ca_l', 'ft_l', 'th_r', 'ca_r', 'ft_r']; JI = {n: i for i, n in enumerate(JN)}
def grp(n):
    n = n.replace('Bip01 ', '')
    for q, s in (('L ', '_l'), ('R ', '_r')):
        if n.startswith(q):
            r = n[2:]
            for a, b in (('UpperArm', 'ua'), ('Forearm', 'la'), ('ForeTwist', 'la'), ('Hand', 'hand'), ('Finger', 'hand'), ('Thigh', 'th'), ('Calf', 'ca'), ('Foot', 'ft'), ('Toe', 'ft')):
                if r.startswith(a): return JI[b+s]
            return JI['spine']
    return JI['pelvis'] if n.startswith('Pelvis') else JI['spine'] if n.startswith('Spine') else JI['neck'] if n.startswith('Neck') else JI['head']
def run(n):
    if os.path.exists(f'{O}/{n}.npz'): return
    d = glob.glob(f'{RB}/*/{n}')[0]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f'{d}/Export/{n}.fbx'); ar = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); ar.animation_data_clear()
    for b in ar.pose.bones: b.matrix_basis = Matrix.Identity(4)
    # relaxed hands: every finger joint bends a little towards the palm
    bpy.context.view_layer.update(); C = dict(zip('01234', (.10, .30, .36, .42, .48)))
    for side in 'LR':
        h = lambda x: ar.matrix_world@ar.data.bones[f'Bip01 {side} {x}'].head_local
        across = (h('Finger1')-h('Finger4')).normalized(); along = (h('Finger2')-h('Hand')).normalized(); palm = along.cross(across)*(1 if side == 'L' else -1); tb = h('Finger0')-h('Hand'); palm = palm if palm.dot(Vector((0, 0, 1)))*0+palm.dot(tb-along*tb.dot(along)-across*tb.dot(across)*0) > 0 or True else -palm
        body = Vector((0, h('Hand').y, h('Hand').z))-h('Hand'); palm = palm if palm.dot(body) > 0 else -palm; ax = along.cross(palm).normalized()
        for b in ar.pose.bones:
            r = b.name.replace(f'Bip01 {side} ', '')
            if r.startswith('Finger') and b.name.startswith(f'Bip01 {side}'):
                a = C[r[6]]*(1 if len(r) == 7 else 1.15); m = (ar.matrix_world@b.bone.matrix_local).to_3x3().normalized(); loc = m.inverted()@ax; b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = Matrix.Rotation(a, 3, loc).to_quaternion()
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); Vs, Ws, Fs, Us, Ms, mats = [], [], [], [], [], []; off = 0
    for o in [o for o in bpy.data.objects if o.type == 'MESH']:
        e = o.evaluated_get(dg); me = e.to_mesh(); N = len(me.vertices); v = np.empty(N*3, 'f4'); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); M = np.array(o.matrix_world); v = v@M[:3, :3].T+M[:3, 3]; w = np.zeros((N, 16), 'f4'); g = [grp(x.name) for x in o.vertex_groups]
        for i, x in enumerate(o.data.vertices):
            for q in x.groups: w[i, g[q.group]] += q.weight
        w /= np.maximum(w.sum(1, keepdims=True), 1e-6); me.calc_loop_triangles(); T = me.loop_triangles; uv = me.uv_layers[0].data
        for t in T: Fs.append([off+i for i in t.vertices]); Us.append([tuple(uv[l].uv) for l in t.loops]); Ms.append(len(mats)+t.material_index)
        mats += [m.name.split('.')[0] for m in o.data.materials]; Vs.append(v); Ws.append(w); off += N
    R = lambda p: np.stack([-p[..., 1], p[..., 0], p[..., 2]], -1); hd = lambda x: np.array(ar.matrix_world@ar.data.bones['Bip01 '+x].head_local)
    J = {'neck': hd('Neck'), 'head': hd('Head')}
    for q, s in (('L', 'l'), ('R', 'r')):
        for a, b in (('UpperArm', 'sh'), ('Forearm', 'el'), ('Hand', 'wr'), ('Thigh', 'th'), ('Calf', 'kn'), ('Foot', 'an')): J[f'{b}_{s}'] = hd(f'{q} {a}')
    J['hip'] = (J['th_l']+J['th_r'])/2; V = R(np.concatenate(Vs)); z = V[:, 2].min()
    V[:, 2] -= z; J = {k: R(v)-np.array([0, 0, z]) for k, v in J.items()}
    import cv2
    tx = {}
    for i, m in enumerate(mats):
        base = next((os.path.basename(p)[:-10] for p in glob.glob(d+'/Textures/*_color.tga') if os.path.basename(p)[:-10] == m), m)
        for k in ('color', 'normal', 'specular'):
            p = f'{d}/Textures/{base}_{k}.tga'
            if not os.path.exists(p): continue
            im = bpy.data.images.load(p); w, h = im.size; a = np.empty(w*h*4, 'f4'); im.pixels.foreach_get(a); a = a.reshape(h, w, 4)[::-1]; al = im.depth == 32 and a[..., 3].min() < .9; a = (np.clip(a, 0, 1)*255+.5).astype('u1'); f = f'{n}_{i}_{k}'+('.png' if al else '.jpg'); cv2.imwrite(f'{O}/{f}', a[..., [2, 1, 0, 3]] if al else a[..., [2, 1, 0]], [] if al else [1, 93]); tx[f'{i}_{k}'] = f
    np.savez_compressed(f'{O}/{n}.npz', V=V.astype('f4'), W=np.concatenate(Ws), F=np.array(Fs, 'i4'), U=np.array(Us, 'f4'), M=np.array(Ms, 'i4'), info=json.dumps({'mats': mats, 'tex': tx}), **{'J_'+k: v.astype('f4') for k, v in J.items()}); print('person', n, V.shape, len(Fs), mats, flush=True)
A = sys.argv[1:]
for n in (sorted(os.path.basename(os.path.dirname(os.path.dirname(p))) for p in glob.glob(RB+'/*/*/Export/*.fbx')) if A == ['all'] else A): run(n)
sys.stdout.flush(); os._exit(0)
