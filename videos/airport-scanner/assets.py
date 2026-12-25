"""makes the x-ray pictures used on screens: python3.11 assets.py"""
from sets import *
from PIL import Image, ImageEnhance, ImageOps, ImageChops
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; R.resolution_x, R.resolution_y = 1600, 900; sc.eevee.taa_render_samples = 24
with world('xr'): noshadow(ob(mesh('wh', lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=3)), M('f7f9fb', 1, emi=1.), (0, 0, -.3))); D = items(True)
with world('shell'):
    sm_ = XR('f2b56a', .12)
    for p, z in [((0, 0, 0), (.55, .37, .22))]: box(p, z, sm_, .045, seg=4)
BG.inputs[1].default_value = 1
for e_ in SKY.color_ramp.elements: e_.color = (.93, .95, .97, 1)
SUN.hide_render = True
def snap(n, *v): look(*v); R.filepath = os.path.join(HERE, n); bpy.ops.render.render(write_still=True)
COL['xr'].hide_render = False; [hide(o) for o in COL['xr'].objects if o.name.startswith('wh') or o.data and o.data.name.startswith('wh')]; snap('x_top.jpg', 0, 0, 0, 0, 89.9, 1.12, 36); snap('x_side.jpg', 0, 0, .0, 0, 3, 1.12, 36)
for v in ('top', 'side'):
    c = Image.open(f'x_{v}.jpg').convert('RGB'); g = ImageOps.grayscale(c); g = ImageOps.autocontrast(g, cutoff=.2); g.convert('RGB').save(f'x_{v}_gray.jpg', quality=93)
    r, gg, b = c.split(); lo = ImageOps.autocontrast(ImageChops.multiply(b, g)); lo.convert('RGB').save(f'x_{v}_low.jpg', quality=93); r.convert('RGB').point(lambda x: int(255*(x/255)**1.0)).save(f'x_{v}_high.jpg', quality=93)
os._exit(0)
