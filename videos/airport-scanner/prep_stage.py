"""Turn 360 photos (Poly Haven, CC0) into stage pictures: normalised light, adverts painted out, stored as small JPGs.
v = (x/(x+1))^(1/2.2), so a shader can undo it. Run after fetch.py; skips finished ones."""
import cv2, numpy as np, os, json, sys, urllib.request, concurrent.futures as cf
H = os.path.dirname(os.path.abspath(__file__)); A = H+'/assets_ph/st'; os.makedirs(A, exist_ok=True)
S = 'rostock_laage_airport autoshop_01 events_hall_interior surgery hospital_room_2 industrial_pipe_and_valve_02 subway_entrance old_room vintage_measuring_lab reading_room dancing_hall photo_studio_01 school_quad brown_photostudio_02'.split()
op = urllib.request.build_opener(); op.addheaders = [('User-Agent', 'Mozilla/5.0 3d-video')]; urllib.request.install_opener(op)
def paste(a, dst, img, dim=1.):
    """dst: 4 corners (tl, tr, br, bl) in 2000 px coordinates; keeps the light on the old poster"""
    k = a.shape[1]/2000; q = np.float32(dst)*k; h, w = img.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q); x0, y0 = np.floor(q.min(0)).astype(int)-4; x1, y1 = np.ceil(q.max(0)).astype(int)+4
    T = np.float64([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]]); r = cv2.warpPerspective(img, T@M, (x1-x0, y1-y0), flags=cv2.INTER_AREA); m = cv2.GaussianBlur(cv2.warpPerspective(np.ones((h, w), 'f4'), T@M, (x1-x0, y1-y0)), (5, 5), 0)[..., None]; a[y0:y1, x0:x1] = a[y0:y1, x0:x1]*(1-m)+r*m*dim
def clone(a, x0, y0, x1, y1, sx, flip=False, f=10):
    k = a.shape[1]/2000; x0, y0, x1, y1, sx, f = [int(v*k) for v in (x0, y0, x1, y1, sx, f)]; W = a.shape[1]; s = a[y0:y1, [(sx+i) % W for i in range(x1-x0)]].copy(); s = s[:, ::-1] if flip else s
    m = np.zeros(s.shape[:2], 'f4'); m[f:-f, f:-f] = 1; m = cv2.GaussianBlur(m, (0, 0), f*.6)[..., None]; a[y0:y1, x0:x1] = a[y0:y1, x0:x1]*(1-m)+s*m
def airport(a):
    sky = cv2.imread(H+'/assets_ph/hdri/kloofendal_48d_partly_cloudy_puresky.hdr', -1); hz = sky.shape[0]//2; W = sky.shape[1]; lum = np.median(a[int(a.shape[0]*.3):int(a.shape[0]*.5)])
    def art(u, tint, land):
        s = sky[hz-620:hz+20, int(u*W):int(u*W)+520].copy(); s = np.minimum(s/np.median(s), 2.2)*np.float32(tint)[::-1]; h = s.shape[0]
        for i in range(land): y = h-1-np.linspace(0, 1, 520); r = np.array([MN(x*.006*(i+1)+u*40+i*9) for x in range(520)]); top = (h*(.62+.13*i)+r*46).astype(int); c = np.float32([.10+.05*i, .26+.05*i, .22-.02*i])[::-1]*(1.0-.15*i); [s.__setitem__((slice(t, None), x), c) for x, t in enumerate(top)]
        return s*lum*1.5
    for q, u, t, l in [([(635, 368), (664, 356), (664, 434), (635, 440)], .1, (.6, .9, 1.1), 2), ([(671, 352), (720, 328), (720, 424), (671, 432)], .3, (1.1, .85, .6), 1), ([(734, 312), (819, 281), (819, 398), (734, 412)], .55, (.7, .95, 1.1), 3), ([(849, 270), (959, 253), (959, 378), (849, 387)], .72, (.55, .85, 1.1), 2), ([(1003, 251), (1147, 266), (1147, 384), (1003, 373)], .2, (1.0, .9, .75), 3), ([(1274, 316), (1328, 340), (1328, 434), (1274, 418)], .42, (.6, .9, 1.05), 2), ([(1334, 344), (1367, 361), (1367, 442), (1334, 435)], .85, (.8, .95, 1.), 1)]: paste(a, q, art(u, t, l))
    clone(a, 1672, 398, 1868, 604, 1868, True); clone(a, 1672, 398, 1700, 604, 1580); clone(a, 70, 478, 280, 656, 270, True); clone(a, 722, 484, 762, 540, 682); clone(a, 1278, 474, 1374, 544, 1186); clone(a, 1890, 452, 1976, 482, 1976)
    k = a.shape[1]/2000; x0, x1, y0, y1 = [int(v*k) for v in (1470, 1625, 352, 400)]; g = a[y0:y1, x0:x1]; e = cv2.medianBlur(np.clip(g/(g+1)*255, 0, 255).astype('u1'), 31).astype('f4')/255; a[y0:y1, x0:x1] = e/np.maximum(1-e, .01)
    return a
def MN(x): i = int(np.floor(x)); f = x-i; f = f*f*(3-2*f); h = lambda n: (np.sin(n*127.1)*43758.5453) % 1*2-1; return h(i)*(1-f)+h(i+1)*f
def run(n):
    out = f'{A}/{n}.jpg'
    if os.path.exists(out) and os.path.exists(out[:-4]+'.json'): return n+' ok'
    p = f'{A}/{n}.hdr'
    if not os.path.exists(p): urllib.request.urlretrieve(f'https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/8k/{n}_8k.hdr', p+'.p'); os.rename(p+'.p', p)
    a = np.clip(np.nan_to_num(cv2.imread(p, -1), nan=0, posinf=300, neginf=0), 0, 300); s = cv2.resize(a, (1024, 512), interpolation=cv2.INTER_AREA); th = (np.arange(512)+.5)/512*np.pi; up = th < np.pi/2
    E = (s[up]*(np.cos(th[up])*np.sin(th[up]))[:, None, None]).sum((0, 1))*(np.pi/512)*(2*np.pi/1024); g = float(E.mean()/np.pi); wb = (E/E.mean())**.65; a = a/g/wb[None, None]
    if n == 'rostock_laage_airport': a = airport(a)
    a = np.clip(np.nan_to_num(a), 0, 300); v = (a/(a+1))**(1/2.2); cv2.imwrite(out, np.clip(v*255+.5, 0, 255).astype('u1'), [1, 93]); cv2.imwrite(out[:-4]+'_l.hdr', cv2.resize(a, (1024, 512), interpolation=cv2.INTER_AREA).astype('f4')); json.dump({'g': g}, open(out[:-4]+'.json', 'w')); return n+' made'
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(2) as ex:
        for r in ex.map(run, sys.argv[1:] or S): print(r, flush=True)
