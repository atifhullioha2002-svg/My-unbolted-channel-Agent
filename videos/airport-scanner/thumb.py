"""python3.11 thumb.py OUTDIR name=x,front,top,tx,ty,tz,az,el,d,fov,shift ... : stills of the open machine for the thumbnail (env RX RY SPP)"""
import sys, os; A = sys.argv[1:]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit, shots, shots2, scene
from kit import SHOTS
SHOTS.sort(key=lambda s: s[0]); s0 = next(s for s in SHOTS if abs(s[0]-109.9) < .01); os.makedirs(A[0], exist_ok=True)
for a in A[1:]:
    n, v = a.split('='); x, f, tp, tx, ty, tz, az, el, d, fov, sh = map(float, v.split(',')); scene.SUNRESET(); s0[1](111., 109.9, 112.15); shots2.mach(111., x, bool(f), bool(tp), True, 1); shots2.G.m.bagx(9); hide(shots2.G.mb.root, False); shots2.G.mb.at((float(os.environ.get('RED', 1.75)), 0, .835)); look(tx, ty, tz, az, el, d, fov); cd.shift_x = sh
    kit.OV.clear(); R.filepath = f'{A[0]}/{n}.jpg'; bpy.ops.render.render(write_still=True); print('OK', n, flush=True)
os._exit(0)
