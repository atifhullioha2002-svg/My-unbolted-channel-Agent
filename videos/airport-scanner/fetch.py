"""Download the free CC0 Poly Haven files the video uses into assets/ (not in git). Safe to run again: finished files are skipped."""
import json, os, sys, urllib.request, concurrent.futures as cf
AS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets_ph')
HDRI = {'hangar_interior': '2k', 'large_corridor': '2k', 'brown_photostudio_02': '2k', 'kloofendal_48d_partly_cloudy_puresky': '4k', 'qwantani_night_puresky': '2k', 'empty_warehouse_01': '2k'}
TEX = '''terrazzo_tiles granite_tile concrete_floor_01 brushed_concrete smooth_concrete_floor hangar_concrete_floor white_plaster_02 grey_plaster beige_wall_001 painted_plaster_wall
wood_table_001 wood_table_worn wood_floor laminate_floor_02 dark_wood oak_veneer_01 metal_plate metal_plate_02 brown_leather fabric_leather_02 leather_red_02 cotton_jersey knitted_fleece denim_fabric denim_fabric_03 waffle_pique_cotton
asphalt_02 asphalt_04 clean_asphalt sparse_grass grey_roof_tiles_02 clay_roof_tiles_02 brick_wall_006 rubber_tiles rubberized_track dirty_carpet blue_metal_plate painted_metal_shutter interior_tiles concrete_wall_008 fabric_pattern_07 scuba_suede corrugated_iron_02 rough_linen hessian_230 poly_wool_herringbone'''.split()
MOD = '''vintage_suitcase boombox portable_cassette_player cassette_player classic_laptop security_camera_01 security_camera_02 potted_plant_01 potted_plant_02 potted_plant_04 pachira_aquatica_01 metal_trash_can korean_fire_extinguisher_01 WetFloorSign_01 modular_street_seating
desk_lamp_arm_01 food_apple_01 russian_food_cans_01 book_encyclopedia_set_01 decorative_book_set_01 wooden_bookshelf_worn WoodenTable_01 covered_car bananas croissant lemon wooden_crate_02 cardboard_box_01 plastic_crate_01 mounted_fluorescent_lights overhead_crane modular_airduct_rectangular_01 modular_airduct_circular_01 power_box_01 utility_box_01
clipboard stationery_supplies digital_wrist_watch round_spectacles garden_gloves_01 metal_office_desk fire_alarm wall_clock Camera_01 street_lamp_01 street_lamp_02 brass_candleholders wooden_candlestick chemistry_set tree_small_02 island_tree_01 pine_tree_01 shrub_01 plastic_bottle_gallon binder_notebook office_notepads'''.split()
op = urllib.request.build_opener(); op.addheaders = [('User-Agent', 'Mozilla/5.0 3d-video')]; urllib.request.install_opener(op)
def files(n):
    try: return json.load(urllib.request.urlopen(f'https://api.polyhaven.com/files/{n}', timeout=60))
    except Exception as e: print('miss', n, e); return {}
def fetch(j):
    url, p = j; p = os.path.join(AS, p)
    if os.path.exists(p) and os.path.getsize(p): return 0
    os.makedirs(os.path.dirname(p), exist_ok=True)
    for k in range(4):
        try: urllib.request.urlretrieve(url, p+'.part'); os.rename(p+'.part', p); return 1
        except Exception as e: err = e
    print('FAILED', url, err); return 0
if __name__ == '__main__':
    J = []
    with cf.ThreadPoolExecutor(12) as ex:
        for (n, r), f in zip(HDRI.items(), ex.map(files, HDRI)):
            if f: J.append((f['hdri'][r]['hdr']['url'], f'hdri/{n}.hdr'))
        for n, f in zip(TEX, ex.map(files, TEX)):
            for k, key in (('diff', 'Diffuse'), ('nor', 'nor_gl'), ('rough', 'Rough')):
                if key in f: J.append((f[key]['2k']['jpg']['url'], f'tex/{n}/{k}.jpg'))
        for n, f in zip(MOD, ex.map(files, MOD)):
            b = f.get('blend', {}).get('1k', {}).get('blend')
            if b: J.append((b['url'], f'mod/{n}/{n}.blend')); J += [(i['url'], f'mod/{n}/{p}') for p, i in b.get('include', {}).items()]
        print(len(J), 'files, new', sum(ex.map(fetch, J)))
