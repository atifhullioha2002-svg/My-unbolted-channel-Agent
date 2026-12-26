"""overlays. python3 comp.py sheet DIR COLS OUT | python3 comp.py part RAWDIR A B OUT.mp4"""
import sys, os, json, glob, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
D0 = os.path.dirname(os.path.abspath(__file__)); FB, FM = f'{D0}/PJS800.ttf', f'{D0}/PJS700.ttf'; NAVY = (22, 35, 59); OR = (255, 106, 31); OR2 = (255, 138, 69); PE = (255, 210, 181)
_f = {}
def F(p, s): return _f.setdefault((p, s), ImageFont.truetype(p, s))
def sm(x): x = max(0, min(1, x)); return x*x*(3-2*x)
TITLE = ('HOW IT ACTUALLY WORKS', 'Airport Scanners'); END = 571.4; DUR = 576.6; _tc = []
def title():
    if _tc: return _tc[0]
    im = Image.composite(Image.new('RGB', (1920, 1080), (11, 18, 34)), Image.new('RGB', (1920, 1080), (34, 50, 90)), Image.radial_gradient('L').resize((1920, 1080))); d = ImageDraw.Draw(im); cx, cy = 960, 400
    H = os.path.dirname(os.path.abspath(__file__)); lg = Image.open(H+'/logo.png').convert('RGBA'); lg = lg.crop(lg.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()); lg.thumbnail((330, 330)); y_ = Image.linear_gradient('L').resize(lg.size).point(lambda v: 255 if v < 205 else max(0, 255-(v-205)*6)); lg.putalpha(ImageChops.multiply(lg.getchannel('A'), y_)); im.paste(lg, (cx-lg.width//2, 285-lg.height//2+20), lg)
    w = Image.open(H+'/logo_word_w.png'); w.thumbnail((300, 70)); im.paste(w, (cx-w.width//2, 768), w)
    d.text((960, 520), TITLE[0], font=F(FM, 36), fill=(223, 230, 245), anchor='mm'); d.text((960, 610), TITLE[1], font=F(FB, 104), fill='white', anchor='mm'); d.rectangle([860, 690, 1060, 696], fill=OR)
    _tc.append(im); return im
def boxes(d, ds, x, y, w, h, A, r=12):
    ds.rounded_rectangle([x+3, y+7, x+w+3, y+h+7], r, fill=(0, 0, 0, int(.4*A))); d.rounded_rectangle([x, y, x+w, y+h], r, fill=NAVY+(A,))
def overlay(im, ovs, t, warn=None):
    ov = Image.new('RGBA', (1920, 1080)); sh = Image.new('RGBA', (1920, 1080)); d = ImageDraw.Draw(ov); ds = ImageDraw.Draw(sh); B = []
    for o in sorted(ovs, key=lambda o: o['k'] != 'label'):
        a = o['a']; A = int(255*a)
        if o['k'] == 'label':
            ax, ay = o['x'], o['y']; w = d.textlength(o['s'], font=F(FM, 34))+44; h = 62
            if warn is not None and (o['z'] < 0 or not (0 < ax < 1920 and 0 < ay < 1080)): warn.append(f'{t:.2f} OFF {o["s"]}')
            x = min(max(ax+o['dx']-w/2, 60), 1860-w); y = min(max(ay+o['dy']-h/2, 50), 1030-h); ex = min(max(ax, x), x+w); ey = min(max(ay, y), y+h)
            d.line([(ax, ay), (ex, ey)], fill=(255, 255, 255, A), width=4); boxes(d, ds, x, y, w, h, A); d.rectangle([x+14, y+h-6, x+w-14, y+h-2], fill=OR+(A,)); d.text((x+22, y+h/2-3), o['s'], font=F(FM, 34), fill=(255, 255, 255, A), anchor='lm'); d.ellipse([ax-9, ay-9, ax+9, ay+9], fill=OR+(A,), outline=(255, 255, 255, A), width=3); B.append((o['s'], x, y, w, h))
        elif o['k'] == 'card':
            L = [l for l in [(o['n'], F(FB, 70), (255, 255, 255), 86), (o['sub'], F(FM, 42), OR2, 56), (o['note'], F(FM, 36), PE, 50)] if l[0]]; w = max(d.textlength(l[0], font=l[1]) for l in L)+76; h = sum(l[3] for l in L)+34; x = 1850-w if o['x'] is None else o['x']; y = o['y']+(1-a)*18
            boxes(d, ds, x, y, w, h, A, 14); d.rectangle([x, y+h, x+w, y+h+5], fill=OR+(A,)); yy = y+17
            for s, f, c, hh in L: d.text((x+w/2, yy+hh/2), s, font=f, fill=c+(A,), anchor='mm'); yy += hh
            B.append((o['n'], x, y, w, h))
        elif o['k'] == 'tag':
            w = d.textlength(o['s'], font=F(FB, 46))+60; x, y = 70, 56-(1-a)*14; boxes(d, ds, x, y, w, 84, A); d.rectangle([x+18, y+74, x+w-18, y+79], fill=OR+(A,)); d.text((x+30, y+40), o['s'], font=F(FB, 46), fill=(255, 255, 255, A), anchor='lm'); B.append((o['s'], x, y, w, 84))
        else: w = d.textlength(o['s'], font=F(FM, 26))+36; boxes(d, ds, 60, 978, w, 48, int(A*.85), 10); d.text((78, 1002), o['s'], font=F(FM, 26), fill=(225, 232, 245, A), anchor='lm'); B.append((o['s'], 60, 978, w, 48))
    if warn is not None:
        for i, p in enumerate(B):
            for q in B[i+1:]:
                if p[1] < q[1]+q[3] and q[1] < p[1]+p[3] and p[2] < q[2]+q[4] and q[2] < p[2]+p[4]: warn.append(f'{t:.2f} OVERLAP {p[0]} / {q[0]}')
    im = Image.alpha_composite(Image.alpha_composite(im.convert('RGBA'), sh.filter(ImageFilter.GaussianBlur(7))), ov).convert('RGB')
    if t < 2.2: im = Image.blend(im, title(), 1-sm((t-1.8)/.4))
    if t > END: im = Image.blend(im, title(), sm((t-END)/.9))
    return im
import numpy as np
_vg = []
def grade(im, t):
    """lens finish: soft glow on highlights, gentle vignette, fine grain"""
    if not _vg:
        y, x = np.mgrid[-1:1:1080j, -1:1:1920j]; _vg.append((1-.20*np.clip((x*x*.75+y*y*.6), 0, 1.4)**1.5)[..., None].astype('f4')); g = np.random.default_rng(1).normal(0, 1, (1200, 2040)).astype('f4'); _vg.append(g)
    a = np.asarray(im, 'f4'); s = im.resize((480, 270), Image.BILINEAR).point(lambda v: max(0, v-205)*3).filter(ImageFilter.GaussianBlur(7)).resize((1920, 1080), Image.BILINEAR); a = a+np.asarray(s, 'f4')*.10; f = int(t*30); ox, oy = (f*37) % 120, (f*53) % 120
    return Image.fromarray(np.clip(a*_vg[0]+_vg[1][oy:oy+1080, ox:ox+1920, None]*1.6, 0, 255).astype('u1'))
def frame(p, t, warn=None): return overlay(grade(Image.open(p).convert('RGB').resize((1920, 1080), Image.LANCZOS), t), json.load(open(p[:-4]+'.json')), t, warn)
if __name__ == '__main__':
    if sys.argv[1] == 'sheet':
        d, c, out = sys.argv[2], int(sys.argv[3]), sys.argv[4]; fs = sorted(glob.glob(d+'/*.jpg')); W = int(os.environ.get('W', 640)); H = W*9//16; S = Image.new('RGB', (c*W, -(-len(fs)//c)*H)); wn = []
        for i, f in enumerate(fs): t = float(os.path.basename(f)[:-4]); im = frame(f, t, wn).resize((W, H), Image.LANCZOS); ImageDraw.Draw(im).text((8, H-26), f'{t:.1f}', fill='yellow', font=F(FM, 20), stroke_width=2, stroke_fill='black'); S.paste(im, ((i % c)*W, (i//c)*H))
        S.save(out, quality=88); print(out, len(fs)); print('\n'.join(wn))
    else:
        raw, a, b, out = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-g', '60', '-video_track_timescale', '30000', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out+'.tmp.mp4'], stdin=subprocess.PIPE)
        for f in range(a, b): ff.stdin.write(frame(f'{raw}/f{f:05d}.jpg', f/30).tobytes())
        ff.stdin.close(); assert ff.wait() == 0; os.rename(out+'.tmp.mp4', out); print('encoded', out)
