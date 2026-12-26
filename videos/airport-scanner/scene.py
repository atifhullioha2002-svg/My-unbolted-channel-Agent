"""python3.11 scene.py still DIR t1 t2 ...  |  python3.11 scene.py range DIR FRAME_A FRAME_B   (env SHOTS=module, RX, RY, SPP)"""
import sys, os, json, time, importlib
A = sys.argv[1:]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
importlib.import_module(os.environ.get('SHOTS', 'shots')); SHOTS.sort(key=lambda s: s[0])
from kit import SHOTS
def draw(t, path):
    i = max(k for k, s in enumerate(SHOTS) if s[0] <= t+1e-6); t0 = SHOTS[i][0]; t1 = SHOTS[i+1][0] if i+1 < len(SHOTS) else 1e9
    SUNRESET(); a = time.time(); SHOTS[i][1](t, t0, t1); json.dump(finish_overlays(), open(path[:-4]+'.json', 'w')); b = time.time()
    R.filepath = path; bpy.ops.render.render(write_still=True); print(f'FRAME {t:.2f} set {b-a:.1f} render {time.time()-b:.1f}', flush=True)
def SUNRESET(): light(); cd.dof.use_dof = False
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
    else:
        for f in range(int(A[2]), int(A[3])):
            p = f'{A[1]}/f{f:05d}.jpg'
            if not os.path.exists(p): draw(f/FPS, p[:-4]+'.tmp.jpg'); os.rename(p[:-4]+'.tmp.json', p[:-4]+'.json'); os.rename(p[:-4]+'.tmp.jpg', p)
    sys.stdout.flush(); os._exit(0)
