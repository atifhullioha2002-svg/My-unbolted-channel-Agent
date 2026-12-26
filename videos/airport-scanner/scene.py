"""python3.11 scene.py still DIR t1 t2 ...  |  python3.11 scene.py range DIR FRAME_A FRAME_B   (env SHOTS=module, RX, RY, SPP)"""
import sys, os, json, time, importlib
A = sys.argv[1:]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit
importlib.import_module(os.environ.get('SHOTS', 'shots')); SHOTS.sort(key=lambda s: s[0])
from kit import SHOTS
from real import ENV
from stage import WHSE
_near = {}
def hairlod(i):
    """fine hair only for people who come close to the camera in this shot; decided once per shot so it never pops"""
    from human import HAIRS
    def seen(): return [not (a.hide_render and b.hide_render) for a, b, p in HAIRS]
    if _near.get('i') != i:
        t0 = SHOTS[i][0]; t1 = SHOTS[i+1][0] if i+1 < len(SHOTS) else 576.6; D = {}
        for k in (0, .5, .99): SHOTS[i][1](lerp(t0, t1, k), t0, t1); bpy.context.view_layer.update(); f = math.tan(kit.cd.angle/2)/math.tan(math.radians(19)); [D.__setitem__(n, min(D.get(n, 99), (p.head.matrix_world.translation-kit.cam.location).length*f)) for n, ((a, b, p), v) in enumerate(zip(HAIRS, seen())) if v]
        _near.clear(); _near.update(i=i, d=D); kit.OV.clear()
    return _near['d'], seen
def draw(t, path):
    i = max(k for k, s in enumerate(SHOTS) if s[0] <= t+1e-6); t0 = SHOTS[i][0]; t1 = SHOTS[i+1][0] if i+1 < len(SHOTS) else 1e9
    SUNRESET(); a = time.time(); D, seen = hairlod(i); SUNRESET(); SHOTS[i][1](t, t0, t1); lod(D, seen()); json.dump(finish_overlays(), open(path[:-4]+'.json', 'w')); b = time.time()
    R.filepath = path; bpy.ops.render.render(write_still=True); print(f'FRAME {t:.2f} set {b-a:.1f} render {time.time()-b:.1f}', flush=True)
def lod(D, vis):
    from human import HAIRS
    for n, ((a, b, p), v) in enumerate(zip(HAIRS, vis)): near = D.get(n, 99) < 3.4; a.hide_render = not (v and near); b.hide_render = not v or near
def SUNRESET(): ENV.image = WHSE; kit.light(); cd.dof.use_dof = False   # night and day shots change the reflection photo; every frame starts from the same one
if __name__ == '__main__':
    os.makedirs(A[1], exist_ok=True)
    if A[0] == 'still':
        ts = [float(x) for x in A[2:]] if A[2] != 'ends' else []
        if A[2] == 'ends': E_ = [s[0] for s in SHOTS]+[575.8]; ts = [x for a, b in zip(E_, E_[1:]) for x in (a+.4, b-.1)]; ts = [t for t in ts if float(A[3]) <= t < float(A[4])]
        for t in ts:
            try: draw(t, f'{A[1]}/{t:07.2f}.jpg')
            except Exception as e: import traceback; print('ERROR at', t); traceback.print_exc(limit=-3)
    elif A[0] == 'meta':          # labels only, frames already rendered
        for f in range(int(A[2]), int(A[3])):
            t = f/FPS; i = max(k for k, s in enumerate(SHOTS) if s[0] <= t+1e-6); SUNRESET(); SHOTS[i][1](t, SHOTS[i][0], SHOTS[i+1][0]); json.dump(finish_overlays(), open(f'{A[1]}/f{f:05d}.json', 'w'))
    elif A[0] == 'odd':           # chosen in-between frames, rendered for real over the made ones
        for f in map(int, A[2:]):
            p = f'{A[1]}/f{f:05d}'
            if not os.path.exists(p+'.real'): draw(f/FPS, p+'.tmp.jpg'); os.rename(p+'.tmp.json', p+'.json'); os.rename(p+'.tmp.jpg', p+'.jpg'); open(p+'.real', 'w').close()
    else:                         # every second frame is rendered, the one between is made by fill.py; both sides of a cut and the ends of a part are always rendered
        sh = lambda f: max(k for k, s in enumerate(SHOTS) if s[0] <= f/FPS+1e-6)
        a, b = int(A[2]), int(A[3])
        for f in range(a, b):
            p = f'{A[1]}/f{f:05d}.jpg'; mid = f % 2 and f+1 < b and (f+1) % 300 and sh(f-1) == sh(f) == sh(f+1)
            if mid:
                if not os.path.exists(p[:-4]+'.json'): t = f/FPS; i = sh(f); SUNRESET(); SHOTS[i][1](t, SHOTS[i][0], SHOTS[i+1][0] if i+1 < len(SHOTS) else 1e9); json.dump(finish_overlays(), open(p[:-4]+'.json', 'w'))
            elif not os.path.exists(p): draw(f/FPS, p[:-4]+'.tmp.jpg'); os.rename(p[:-4]+'.tmp.json', p[:-4]+'.json'); os.rename(p[:-4]+'.tmp.jpg', p)
    sys.stdout.flush(); os._exit(0)
