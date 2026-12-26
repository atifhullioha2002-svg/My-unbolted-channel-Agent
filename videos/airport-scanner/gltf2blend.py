"""Models saved by a newer Blender: take the glTF version from Poly Haven and store it as a file this Blender can read."""
import bpy, sys, os, json, urllib.request
AS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets_ph'); op = urllib.request.build_opener(); op.addheaders = [('User-Agent', 'Mozilla/5.0 3d-video')]; urllib.request.install_opener(op)
def new(b):
    import zstandard
    d = open(b, 'rb').read(16)
    if d[:4] == b'\x28\xb5\x2f\xfd': d = zstandard.ZstdDecompressor().stream_reader(open(b, 'rb')).read(16)
    return d[:9] == b'BLENDER17'
for n in sys.argv[1:] or sorted(os.listdir(AS+'/mod')):
    b = f'{AS}/mod/{n}/{n}.blend'
    if os.path.exists(b) and not new(b): continue
    try:
        f = json.load(urllib.request.urlopen(f'https://api.polyhaven.com/files/{n}', timeout=60))['gltf']['1k']['gltf']; d = f'{AS}/mod/{n}/g'
        for u, p in [(f['url'], n+'.gltf')]+[(i['url'], q) for q, i in f['include'].items()]: os.makedirs(os.path.dirname(f'{d}/{p}'), exist_ok=True); os.path.exists(f'{d}/{p}') or urllib.request.urlretrieve(u, f'{d}/{p}')
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f'{d}/{n}.gltf'); os.path.exists(b) and os.remove(b); bpy.ops.wm.save_as_mainfile(filepath=b, compress=False); print('OK', n, [o.name for o in bpy.data.objects][:8], flush=True)
    except Exception as e: print('ERR', n, e, flush=True)
os._exit(0)
