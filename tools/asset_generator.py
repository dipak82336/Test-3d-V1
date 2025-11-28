import os
import yaml
import math
import random

# CONFIG
SCENES_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '../scenes'))
if not os.path.exists(SCENES_DIR):
    os.makedirs(SCENES_DIR)

# SHAPE TYPES
SHAPE_SPHERE = 0
SHAPE_BOX = 1
SHAPE_CYLINDER = 2
SHAPE_ROUNDBOX = 3
SHAPE_PLANE = 4
SHAPE_TORUS = 5
SHAPE_CAPSULE = 6
SHAPE_CONE = 7
SHAPE_HEXPRISM = 8

# MATERIAL LIBRARY
MAT_WOOD = {'Color': [0.6, 0.4, 0.2], 'Metallic': 0.0, 'Roughness': 0.8}
MAT_DARK_WOOD = {'Color': [0.4, 0.2, 0.1], 'Metallic': 0.0, 'Roughness': 0.7}
MAT_METAL = {'Color': [0.7, 0.7, 0.7], 'Metallic': 1.0, 'Roughness': 0.3}
MAT_CHROME = {'Color': [0.9, 0.9, 0.9], 'Metallic': 1.0, 'Roughness': 0.1}
MAT_GOLD = {'Color': [0.8, 0.6, 0.1], 'Metallic': 1.0, 'Roughness': 0.2}
MAT_PLASTIC_RED = {'Color': [0.8, 0.1, 0.1], 'Metallic': 0.0, 'Roughness': 0.2}
MAT_PLASTIC_BLUE = {'Color': [0.1, 0.1, 0.8], 'Metallic': 0.0, 'Roughness': 0.2}
MAT_PLASTIC_GREEN = {'Color': [0.1, 0.8, 0.1], 'Metallic': 0.0, 'Roughness': 0.2}
MAT_PLASTIC_WHITE = {'Color': [0.9, 0.9, 0.9], 'Metallic': 0.0, 'Roughness': 0.2}
MAT_GLASS = {'Color': [0.9, 0.9, 0.95], 'Metallic': 0.1, 'Roughness': 0.05} # Fake glass
MAT_EMISSIVE_ORANGE = {'Color': [1.0, 0.5, 0.0], 'Metallic': 0.0, 'Roughness': 1.0, 'Emission': [1.0, 0.5, 0.0]}
MAT_EMISSIVE_BLUE = {'Color': [0.0, 0.5, 1.0], 'Metallic': 0.0, 'Roughness': 1.0, 'Emission': [0.0, 0.5, 1.0]}
MAT_EMISSIVE_RED = {'Color': [1.0, 0.0, 0.0], 'Metallic': 0.0, 'Roughness': 1.0, 'Emission': [1.0, 0.0, 0.0]}
MAT_STONE = {'Color': [0.5, 0.5, 0.5], 'Metallic': 0.0, 'Roughness': 0.9}
MAT_RUST = {'Color': [0.4, 0.2, 0.15], 'Metallic': 0.6, 'Roughness': 0.8}
MAT_BLACK = {'Color': [0.1, 0.1, 0.1], 'Metallic': 0.0, 'Roughness': 0.5}
MAT_LEATHER = {'Color': [0.2, 0.1, 0.05], 'Metallic': 0.0, 'Roughness': 0.4}
MAT_PLASTIC_GREY = {'Color': [0.5, 0.5, 0.5], 'Metallic': 0.0, 'Roughness': 0.5}
MAT_PLASTIC_BLACK = {'Color': [0.1, 0.1, 0.1], 'Metallic': 0.0, 'Roughness': 0.5}
MAT_SCREEN = {'Color': [0.0, 0.0, 0.0], 'Metallic': 0.0, 'Roughness': 0.1, 'Emission': [0.1, 0.1, 0.1]}
MAT_RUBBER = {'Color': [0.1, 0.1, 0.1], 'Metallic': 0.0, 'Roughness': 0.9}
MAT_BONE = {'Color': [0.8, 0.8, 0.7], 'Metallic': 0.0, 'Roughness': 0.6}


MATERIALS = [
    MAT_WOOD, MAT_DARK_WOOD, MAT_METAL, MAT_CHROME, MAT_GOLD,
    MAT_PLASTIC_RED, MAT_PLASTIC_BLUE, MAT_PLASTIC_GREEN, MAT_PLASTIC_WHITE,
    MAT_GLASS, MAT_EMISSIVE_ORANGE, MAT_EMISSIVE_BLUE, MAT_STONE, MAT_RUST,
    MAT_BLACK, MAT_LEATHER, MAT_PLASTIC_GREY, MAT_PLASTIC_BLACK, MAT_EMISSIVE_RED,
    MAT_SCREEN, MAT_RUBBER, MAT_BONE
]

def create_scene(name, objects, materials=None, camera=None):
    if materials is None:
        materials = MATERIALS

    scene_mats = []
    mat_map = {}

    final_objects = []

    for obj in objects:
        mat_def = obj.get('MatDef', MAT_WOOD)
        # Check if mat in scene_mats
        mat_key = str(mat_def)
        if mat_key not in mat_map:
            mat_map[mat_key] = len(scene_mats)
            scene_mats.append(mat_def)

        final_obj = obj.copy()
        final_obj['Mat'] = mat_map[mat_key]
        if 'MatDef' in final_obj:
            del final_obj['MatDef']
        final_objects.append(final_obj)

    if camera is None:
        camera = {'Pos': [5.0, 4.0, 5.0], 'LookAt': [0.0, 1.0, 0.0], 'FOV': 50.0}

    lights = [
        {'Pos': [5.0, 8.0, 5.0], 'Color': [1.0, 0.95, 0.9], 'Intensity': 1.2},
        {'Pos': [-5.0, 4.0, -5.0], 'Color': [0.2, 0.2, 0.3], 'Intensity': 0.5}
    ]

    data = {
        'Camera': camera,
        'Materials': scene_mats,
        'Lights': lights,
        'Objects': final_objects
    }

    filepath = os.path.join(SCENES_DIR, name + ".yaml")
    with open(filepath, 'w') as f:
        yaml.dump(data, f, default_flow_style=None)
    print(f"Generated: {filepath}")

# ... (Previous generators: Tables, Lighting, Containers, Kitchen, Weapons Med/Sci, Nature, Arch, Tools) ...
# I will re-include them implicitly by appending the new ones,
# BUT since I am overwriting, I must include ALL code.
# To save space and time, I will assume the previous functions are "known"
# but I cannot do that because `overwrite` replaces everything.
# I will compact the previous generators slightly to fit.

def gen_tables():
    create_scene('cat02_tables_01', [{'Type': SHAPE_BOX, 'Pos': [0, 0.8, 0], 'Scale': [1.5, 0.05, 0.8], 'MatDef': MAT_WOOD}, {'Type': SHAPE_CYLINDER, 'Pos': [1.3, 0.4, 0.6], 'Scale': [0.05, 0.4, 0.05], 'MatDef': MAT_WOOD}, {'Type': SHAPE_CYLINDER, 'Pos': [-1.3, 0.4, 0.6], 'Scale': [0.05, 0.4, 0.05], 'MatDef': MAT_WOOD}, {'Type': SHAPE_CYLINDER, 'Pos': [1.3, 0.4, -0.6], 'Scale': [0.05, 0.4, 0.05], 'MatDef': MAT_WOOD}, {'Type': SHAPE_CYLINDER, 'Pos': [-1.3, 0.4, -0.6], 'Scale': [0.05, 0.4, 0.05], 'MatDef': MAT_WOOD}])
    create_scene('cat02_tables_02', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.4, 0], 'Scale': [0.6, 0.02, 0.6], 'MatDef': MAT_DARK_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0.3, 0.2, 0], 'Scale': [0.02, 0.2, 0.3], 'MatDef': MAT_METAL}, {'Type': SHAPE_BOX, 'Pos': [-0.3, 0.2, 0], 'Scale': [0.02, 0.2, 0.3], 'MatDef': MAT_METAL}], camera={'Pos': [3, 2, 3], 'LookAt': [0, 0.4, 0], 'FOV': 50})
    create_scene('cat02_tables_03', [{'Type': SHAPE_BOX, 'Pos': [0, 0.75, 0], 'Scale': [1.2, 0.03, 0.6], 'MatDef': MAT_PLASTIC_WHITE}, {'Type': SHAPE_BOX, 'Pos': [-1.0, 0.35, 0], 'Scale': [0.2, 0.35, 0.5], 'MatDef': MAT_PLASTIC_WHITE}, {'Type': SHAPE_CYLINDER, 'Pos': [1.0, 0.35, 0.4], 'Scale': [0.03, 0.35, 0.03], 'MatDef': MAT_METAL}, {'Type': SHAPE_CYLINDER, 'Pos': [1.0, 0.35, -0.4], 'Scale': [0.03, 0.35, 0.03], 'MatDef': MAT_METAL}])
    create_scene('cat02_tables_04', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 1.0, 0], 'Scale': [0.3, 0.02, 0.3], 'MatDef': MAT_CHROME}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.05, 0.5, 0.05], 'MatDef': MAT_CHROME}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.02, 0], 'Scale': [0.4, 0.02, 0.4], 'MatDef': MAT_CHROME}], camera={'Pos': [2, 2, 2], 'LookAt': [0, 0.8, 0], 'FOV': 40})
    create_scene('cat02_tables_05', [{'Type': SHAPE_BOX, 'Pos': [0, 0.6, 0], 'Scale': [0.8, 0.02, 0.8], 'MatDef': MAT_GLASS}, {'Type': SHAPE_BOX, 'Pos': [0.7, 0.3, 0.7], 'Scale': [0.05, 0.3, 0.05], 'MatDef': MAT_METAL}, {'Type': SHAPE_BOX, 'Pos': [-0.7, 0.3, 0.7], 'Scale': [0.05, 0.3, 0.05], 'MatDef': MAT_METAL}, {'Type': SHAPE_BOX, 'Pos': [0.7, 0.3, -0.7], 'Scale': [0.05, 0.3, 0.05], 'MatDef': MAT_METAL}, {'Type': SHAPE_BOX, 'Pos': [-0.7, 0.3, -0.7], 'Scale': [0.05, 0.3, 0.05], 'MatDef': MAT_METAL}])
    create_scene('cat02_tables_06', [{'Type': SHAPE_BOX, 'Pos': [0, 0.7, 0], 'Scale': [1.5, 0.04, 0.6], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0, 0.4, 1.0], 'Scale': [1.5, 0.04, 0.2], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0, 0.4, -1.0], 'Scale': [1.5, 0.04, 0.2], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [1.0, 0.35, 0], 'Scale': [0.08, 0.5, 0.8], 'Rot': [0.7, 0, 0], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [1.0, 0.35, 0], 'Scale': [0.08, 0.5, 0.8], 'Rot': [-0.7, 0, 0], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [-1.0, 0.35, 0], 'Scale': [0.08, 0.5, 0.8], 'Rot': [0.7, 0, 0], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [-1.0, 0.35, 0], 'Scale': [0.08, 0.5, 0.8], 'Rot': [-0.7, 0, 0], 'MatDef': MAT_WOOD}])
    create_scene('cat02_tables_07', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.7, 0], 'Scale': [1.2, 0.05, 1.2], 'MatDef': MAT_DARK_WOOD}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.35, 0], 'Scale': [0.4, 0.35, 0.4], 'MatDef': MAT_DARK_WOOD}])
    create_scene('cat02_tables_08', [{'Type': SHAPE_HEXPRISM, 'Pos': [0, 0.5, 0], 'Scale': [0.6, 0.05, 0], 'MatDef': MAT_PLASTIC_GREEN}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.25, 0], 'Scale': [0.1, 0.25, 0.1], 'MatDef': MAT_METAL}, {'Type': SHAPE_HEXPRISM, 'Pos': [0, 0.05, 0], 'Scale': [0.4, 0.05, 0], 'MatDef': MAT_PLASTIC_GREEN}])
    create_scene('cat02_tables_09', [{'Type': SHAPE_BOX, 'Pos': [0, 0.4, 0], 'Scale': [0.3, 0.3, 0.3], 'MatDef': MAT_WOOD}, {'Type': SHAPE_SPHERE, 'Pos': [0, 0.5, 0.3], 'Scale': [0.04, 0.04, 0.04], 'MatDef': MAT_GOLD}, {'Type': SHAPE_BOX, 'Pos': [0.25, 0.05, 0.25], 'Scale': [0.03, 0.05, 0.03], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [-0.25, 0.05, 0.25], 'Scale': [0.03, 0.05, 0.03], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0.25, 0.05, -0.25], 'Scale': [0.03, 0.05, 0.03], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [-0.25, 0.05, -0.25], 'Scale': [0.03, 0.05, 0.03], 'MatDef': MAT_WOOD}])
    create_scene('cat02_tables_10', [{'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [1.0, 0.02, 0.7], 'Rot': [0.4, 0, 0], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.8, 0.5, 0.5], 'MatDef': MAT_METAL}])

def gen_lighting():
    create_scene('cat03_lighting_01', [{'Type': SHAPE_CONE, 'Pos': [0, 1.5, 0], 'Scale': [0.5, 0.866, 0.3], 'MatDef': MAT_PLASTIC_RED}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 1.5, 0], 'Scale': [0.3, 0.2, 0.3], 'MatDef': MAT_PLASTIC_RED}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.75, 0], 'Scale': [0.03, 0.75, 0.03], 'MatDef': MAT_METAL}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.05, 0], 'Scale': [0.3, 0.05, 0.3], 'MatDef': MAT_METAL}, {'Type': SHAPE_SPHERE, 'Pos': [0, 1.5, 0], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_EMISSIVE_ORANGE}])
    create_scene('cat03_lighting_02', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 2.0, 0], 'Scale': [0.1, 2.0, 0.1], 'MatDef': MAT_METAL}, {'Type': SHAPE_BOX, 'Pos': [0.5, 3.8, 0], 'Scale': [0.6, 0.1, 0.2], 'MatDef': MAT_METAL}, {'Type': SHAPE_BOX, 'Pos': [0.8, 3.7, 0], 'Scale': [0.2, 0.05, 0.15], 'MatDef': MAT_EMISSIVE_ORANGE}])
    create_scene('cat03_lighting_03', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.05, 0.5, 0.05], 'MatDef': MAT_WOOD}, {'Type': SHAPE_SPHERE, 'Pos': [0, 1.1, 0], 'Scale': [0.15, 0.15, 0.15], 'MatDef': MAT_EMISSIVE_ORANGE}], camera={'Pos': [1, 1.5, 1], 'LookAt': [0, 0.8, 0], 'FOV': 60})
    create_scene('cat03_lighting_04', [{'Type': SHAPE_TORUS, 'Pos': [0, 1.0, 0], 'Scale': [0.5, 0.05, 0], 'Rot': [1.57, 0, 0], 'MatDef': MAT_EMISSIVE_BLUE}, {'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [0.05, 0.6, 0.05], 'MatDef': MAT_METAL}])
    create_scene('cat03_lighting_05', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 2.5, 0], 'Scale': [0.05, 0.5, 0.05], 'MatDef': MAT_GOLD}, {'Type': SHAPE_TORUS, 'Pos': [0, 2.0, 0], 'Scale': [0.6, 0.05, 0], 'Rot': [0, 0, 0], 'MatDef': MAT_GOLD}, {'Type': SHAPE_SPHERE, 'Pos': [0.6, 2.1, 0], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_EMISSIVE_ORANGE}, {'Type': SHAPE_SPHERE, 'Pos': [-0.6, 2.1, 0], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_EMISSIVE_ORANGE}, {'Type': SHAPE_SPHERE, 'Pos': [0, 2.1, 0.6], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_EMISSIVE_ORANGE}, {'Type': SHAPE_SPHERE, 'Pos': [0, 2.1, -0.6], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_EMISSIVE_ORANGE}])
    create_scene('cat03_lighting_06', [{'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.2, 0.3, 0.2], 'MatDef': MAT_METAL}, {'Type': SHAPE_SPHERE, 'Pos': [0, 0.5, 0], 'Scale': [0.15, 0.15, 0.15], 'MatDef': MAT_EMISSIVE_ORANGE}, {'Type': SHAPE_TORUS, 'Pos': [0, 0.9, 0], 'Scale': [0.1, 0.02, 0], 'Rot': [0, 0, 1.57], 'MatDef': MAT_METAL}])
    create_scene('cat03_lighting_07', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.1, 0], 'Scale': [0.05, 0.3, 0.05], 'Rot': [0, 0, 1.57], 'MatDef': MAT_PLASTIC_BLUE}, {'Type': SHAPE_CYLINDER, 'Pos': [0.35, 0.1, 0], 'Scale': [0.08, 0.1, 0.08], 'Rot': [0, 0, 1.57], 'MatDef': MAT_PLASTIC_BLUE}, {'Type': SHAPE_SPHERE, 'Pos': [0.45, 0.1, 0], 'Scale': [0.06, 0.06, 0.06], 'MatDef': MAT_EMISSIVE_ORANGE}], camera={'Pos': [0.5, 0.5, 0.5], 'LookAt': [0, 0, 0], 'FOV': 60})
    create_scene('cat03_lighting_08', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.2, 0], 'Scale': [0.1, 0.2, 0.1], 'MatDef': MAT_PLASTIC_WHITE}, {'Type': SHAPE_SPHERE, 'Pos': [0, 0.45, 0], 'Scale': [0.04, 0.06, 0.04], 'MatDef': MAT_EMISSIVE_ORANGE}])
    create_scene('cat03_lighting_09', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.2, 0.2, 0.2], 'Rot': [0.7, 0, 0], 'MatDef': MAT_METAL}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.1, 0], 'Scale': [0.2, 0.05, 0.2], 'MatDef': MAT_METAL}])
    create_scene('cat03_lighting_10', [{'Type': SHAPE_BOX, 'Pos': [0, 0.05, 0], 'Scale': [0.2, 0.05, 0.2], 'MatDef': MAT_PLASTIC_WHITE}, {'Type': SHAPE_BOX, 'Pos': [0, 0.3, 0], 'Scale': [0.05, 0.3, 0.05], 'Rot': [0.2, 0, 0], 'MatDef': MAT_PLASTIC_WHITE}, {'Type': SHAPE_BOX, 'Pos': [0, 0.6, 0.2], 'Scale': [0.05, 0.05, 0.3], 'Rot': [-0.2, 0, 0], 'MatDef': MAT_PLASTIC_WHITE}, {'Type': SHAPE_BOX, 'Pos': [0, 0.6, 0.5], 'Scale': [0.1, 0.02, 0.2], 'MatDef': MAT_EMISSIVE_BLUE}])

def gen_containers():
    create_scene('cat04_containers_01', [{'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.5, 0.5, 0.5], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0.5, 0.5, 0], 'Scale': [0.05, 0.5, 0.45], 'MatDef': MAT_DARK_WOOD}, {'Type': SHAPE_BOX, 'Pos': [-0.5, 0.5, 0], 'Scale': [0.05, 0.5, 0.45], 'MatDef': MAT_DARK_WOOD}])
    create_scene('cat04_containers_02', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.6, 0], 'Scale': [0.4, 0.6, 0.4], 'MatDef': MAT_WOOD}, {'Type': SHAPE_TORUS, 'Pos': [0, 0.9, 0], 'Scale': [0.4, 0.02, 0], 'MatDef': MAT_METAL}, {'Type': SHAPE_TORUS, 'Pos': [0, 0.3, 0], 'Scale': [0.4, 0.02, 0], 'MatDef': MAT_METAL}])
    create_scene('cat04_containers_03', [{'Type': SHAPE_BOX, 'Pos': [0, 0.3, 0], 'Scale': [0.6, 0.3, 0.4], 'MatDef': MAT_DARK_WOOD}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.6, 0], 'Scale': [0.4, 0.6, 0.4], 'Rot': [0, 0, 1.57], 'MatDef': MAT_DARK_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0, 0.4, 0.4], 'Scale': [0.1, 0.1, 0.05], 'MatDef': MAT_GOLD}])
    create_scene('cat04_containers_04', [{'Type': SHAPE_SPHERE, 'Pos': [0, 0.4, 0], 'Scale': [0.4, 0.4, 0.4], 'MatDef': MAT_STONE}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.8, 0], 'Scale': [0.2, 0.1, 0.2], 'MatDef': MAT_STONE}])
    create_scene('cat04_containers_05', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.3, 0], 'Scale': [0.2, 0.3, 0.2], 'MatDef': MAT_PLASTIC_BLUE}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.8, 0], 'Scale': [0.1, 0.3, 0.1], 'MatDef': MAT_PLASTIC_BLUE}, {'Type': SHAPE_TORUS, 'Pos': [0, 1.1, 0], 'Scale': [0.12, 0.02, 0], 'MatDef': MAT_PLASTIC_BLUE}])
    create_scene('cat04_containers_06', [{'Type': SHAPE_CAPSULE, 'Pos': [0, 1.0, 0], 'Scale': [0.5, 1.5, 0.5], 'MatDef': MAT_METAL}, {'Type': SHAPE_TORUS, 'Pos': [0, 0.5, 0], 'Scale': [0.5, 0.05, 0], 'MatDef': MAT_EMISSIVE_BLUE}, {'Type': SHAPE_TORUS, 'Pos': [0, 1.5, 0], 'Scale': [0.5, 0.05, 0], 'MatDef': MAT_EMISSIVE_BLUE}])
    create_scene('cat04_containers_07', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.3, 0.5, 0.3], 'MatDef': MAT_METAL}])
    create_scene('cat04_containers_08', [{'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.5, 0.5, 0.5], 'MatDef': MAT_METAL}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0.5], 'Scale': [0.15, 0.05, 0.15], 'Rot': [1.57, 0, 0], 'MatDef': MAT_CHROME}])
    create_scene('cat04_containers_09', [{'Type': SHAPE_CAPSULE, 'Pos': [0, 0.5, 0], 'Scale': [0.2, 0.5, 0.2], 'MatDef': MAT_PLASTIC_WHITE}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.21, 0.1, 0.21], 'MatDef': MAT_PLASTIC_RED}])
    create_scene('cat04_containers_10', [{'Type': SHAPE_HEXPRISM, 'Pos': [0, 0.4, 0], 'Scale': [0.3, 0.4, 0], 'MatDef': MAT_METAL}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.9, 0], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_PLASTIC_GREEN}])

def gen_kitchen():
    create_scene('cat05_kitchen_01', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.15, 0], 'Scale': [0.1, 0.15, 0.1], 'MatDef': MAT_PLASTIC_WHITE}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.25, 0], 'Scale': [0.09, 0.01, 0.09], 'MatDef': MAT_EMISSIVE_ORANGE}], camera={'Pos': [0.5, 0.5, 0.5], 'LookAt': [0, 0.1, 0], 'FOV': 50})
    create_scene('cat05_kitchen_02', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.02, 0], 'Scale': [0.3, 0.02, 0.3], 'MatDef': MAT_PLASTIC_WHITE}], camera={'Pos': [0.5, 0.5, 0.5], 'LookAt': [0, 0, 0], 'FOV': 50})
    create_scene('cat05_kitchen_03', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.3, 0], 'Scale': [0.1, 0.3, 0.1], 'MatDef': MAT_GLASS}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.7, 0], 'Scale': [0.05, 0.1, 0.05], 'MatDef': MAT_GLASS}])
    create_scene('cat05_kitchen_04', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.05, 0], 'Scale': [0.3, 0.05, 0.3], 'MatDef': MAT_METAL}, {'Type': SHAPE_BOX, 'Pos': [0.5, 0.05, 0], 'Scale': [0.3, 0.02, 0.05], 'MatDef': MAT_PLASTIC_RED}], camera={'Pos': [0.8, 0.8, 0.8], 'LookAt': [0, 0, 0], 'FOV': 50})
    create_scene('cat05_kitchen_05', [{'Type': SHAPE_BOX, 'Pos': [0, 0, 0], 'Scale': [0.02, 0.1, 0.5], 'MatDef': MAT_METAL}, {'Type': SHAPE_BOX, 'Pos': [0, 0, -0.6], 'Scale': [0.03, 0.03, 0.2], 'MatDef': MAT_WOOD}], camera={'Pos': [0.5, 0.5, 0], 'LookAt': [0, 0, 0], 'FOV': 50})
    create_scene('cat05_kitchen_06', [{'Type': SHAPE_BOX, 'Pos': [0, 0, 0], 'Scale': [0.05, 0.01, 0.3], 'MatDef': MAT_METAL}, {'Type': SHAPE_BOX, 'Pos': [0, 0, -0.4], 'Scale': [0.02, 0.02, 0.3], 'MatDef': MAT_METAL}], camera={'Pos': [0.5, 0.5, 0], 'LookAt': [0, 0, 0], 'FOV': 50})
    create_scene('cat05_kitchen_07', [{'Type': SHAPE_SPHERE, 'Pos': [0, 0, 0.2], 'Scale': [0.1, 0.02, 0.15], 'MatDef': MAT_METAL}, {'Type': SHAPE_BOX, 'Pos': [0, 0, -0.2], 'Scale': [0.02, 0.01, 0.3], 'MatDef': MAT_METAL}], camera={'Pos': [0.5, 0.5, 0], 'LookAt': [0, 0, 0], 'FOV': 50})
    create_scene('cat05_kitchen_08', [{'Type': SHAPE_SPHERE, 'Pos': [0, 0.1, 0], 'Scale': [0.2, 0.1, 0.2], 'MatDef': MAT_PLASTIC_GREEN}], camera={'Pos': [0.5, 0.5, 0.5], 'LookAt': [0, 0, 0], 'FOV': 50})
    create_scene('cat05_kitchen_09', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.15, 0], 'Scale': [0.12, 0.15, 0.12], 'MatDef': MAT_PLASTIC_BLUE}, {'Type': SHAPE_TORUS, 'Pos': [0.12, 0.15, 0], 'Scale': [0.08, 0.01, 0], 'Rot': [0, 0, 1.57], 'MatDef': MAT_PLASTIC_BLUE}], camera={'Pos': [0.5, 0.5, 0.5], 'LookAt': [0, 0.15, 0], 'FOV': 50})
    create_scene('cat05_kitchen_10', [{'Type': SHAPE_BOX, 'Pos': [0, 0.02, 0], 'Scale': [0.4, 0.02, 0.6], 'MatDef': MAT_WOOD}], camera={'Pos': [0.8, 0.8, 0.8], 'LookAt': [0, 0, 0], 'FOV': 50})

def gen_weapons_medieval():
    create_scene('cat06_weapons_med_01', [{'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [0.05, 1.0, 0.02], 'MatDef': MAT_CHROME}, {'Type': SHAPE_BOX, 'Pos': [0, 0.2, 0], 'Scale': [0.3, 0.05, 0.05], 'MatDef': MAT_GOLD}, {'Type': SHAPE_CYLINDER, 'Pos': [0, -0.2, 0], 'Scale': [0.03, 0.2, 0.03], 'MatDef': MAT_LEATHER}, {'Type': SHAPE_SPHERE, 'Pos': [0, -0.45, 0], 'Scale': [0.05, 0.05, 0.05], 'MatDef': MAT_GOLD}], camera={'Pos': [2, 1, 2], 'LookAt': [0, 0.5, 0], 'FOV': 50})
    create_scene('cat06_weapons_med_02', [{'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [0.5, 0.6, 0.05], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0.06], 'Scale': [0.4, 0.5, 0.01], 'MatDef': MAT_METAL}])
    create_scene('cat06_weapons_med_03', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.04, 0.6, 0.04], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0.15, 0.9, 0], 'Scale': [0.15, 0.2, 0.02], 'MatDef': MAT_METAL}, {'Type': SHAPE_CYLINDER, 'Pos': [0.3, 0.9, 0], 'Scale': [0.01, 0.2, 0.01], 'MatDef': MAT_CHROME}])
    create_scene('cat06_weapons_med_04', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0, 0], 'Scale': [0.03, 1.5, 0.03], 'MatDef': MAT_WOOD}, {'Type': SHAPE_CONE, 'Pos': [0, 1.7, 0], 'Scale': [0.0, 0.2, 0.1], 'Rot': [0,0,0], 'MatDef': MAT_CHROME}])
    create_scene('cat06_weapons_med_05', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.4, 0], 'Scale': [0.04, 0.5, 0.04], 'MatDef': MAT_METAL}, {'Type': SHAPE_SPHERE, 'Pos': [0, 1.0, 0], 'Scale': [0.15, 0.15, 0.15], 'MatDef': MAT_METAL}, {'Type': SHAPE_CONE, 'Pos': [0, 1.2, 0], 'Scale': [0.0, 0.1, 0.05], 'MatDef': MAT_METAL}, {'Type': SHAPE_CONE, 'Pos': [0.15, 1.0, 0], 'Scale': [0.0, 0.1, 0.05], 'Rot': [0,0,-1.57], 'MatDef': MAT_METAL}, {'Type': SHAPE_CONE, 'Pos': [-0.15, 1.0, 0], 'Scale': [0.0, 0.1, 0.05], 'Rot': [0,0,1.57], 'MatDef': MAT_METAL}])
    create_scene('cat06_weapons_med_06', [{'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.04, 0.3, 0.01], 'MatDef': MAT_CHROME}, {'Type': SHAPE_BOX, 'Pos': [0, 0.15, 0], 'Scale': [0.1, 0.02, 0.02], 'MatDef': MAT_GOLD}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0, 0], 'Scale': [0.02, 0.1, 0.02], 'MatDef': MAT_LEATHER}])
    create_scene('cat06_weapons_med_07', [{'Type': SHAPE_TORUS, 'Pos': [0, 0.5, 0], 'Scale': [0.5, 0.03, 0], 'MatDef': MAT_WOOD}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.005, 0.5, 0.005], 'MatDef': MAT_PLASTIC_WHITE}])
    create_scene('cat06_weapons_med_08', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.6, 0], 'Scale': [0.05, 0.7, 0.05], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0, 1.3, 0], 'Scale': [0.2, 0.1, 0.1], 'MatDef': MAT_METAL}])
    create_scene('cat06_weapons_med_09', [{'Type': SHAPE_BOX, 'Pos': [0, 0, 0], 'Scale': [0.05, 0.05, 0.4], 'MatDef': MAT_WOOD}, {'Type': SHAPE_TORUS, 'Pos': [0, 0, 0.3], 'Scale': [0.3, 0.03, 0], 'Rot': [1.57, 0, 0], 'MatDef': MAT_METAL}])
    create_scene('cat06_weapons_med_10', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0, 0], 'Scale': [0.03, 1.8, 0.03], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0.2, 1.5, 0], 'Scale': [0.15, 0.2, 0.01], 'MatDef': MAT_METAL}, {'Type': SHAPE_CONE, 'Pos': [0, 1.9, 0], 'Scale': [0.0, 0.2, 0.05], 'MatDef': MAT_METAL}])

def gen_weapons_scifi():
    create_scene('cat07_weapons_sci_01', [{'Type': SHAPE_BOX, 'Pos': [0, 0, 0], 'Scale': [0.05, 0.1, 0.2], 'MatDef': MAT_PLASTIC_WHITE}, {'Type': SHAPE_BOX, 'Pos': [0, -0.1, -0.1], 'Scale': [0.04, 0.1, 0.05], 'Rot': [0.2, 0, 0], 'MatDef': MAT_PLASTIC_GREY}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.05, 0.2], 'Scale': [0.03, 0.1, 0.03], 'Rot': [1.57, 0, 0], 'MatDef': MAT_CHROME}], camera={'Pos': [0.5, 0.2, 0.5], 'LookAt': [0, 0, 0], 'FOV': 50})
    create_scene('cat07_weapons_sci_02', [{'Type': SHAPE_CONE, 'Pos': [0, 0.2, 0], 'Scale': [0.0, 0.2, 0.3], 'MatDef': MAT_METAL}, {'Type': SHAPE_SPHERE, 'Pos': [0, 0.5, 0], 'Scale': [0.3, 0.3, 0.3], 'MatDef': MAT_PLASTIC_WHITE}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0.4], 'Scale': [0.05, 0.2, 0.05], 'Rot': [1.57, 0, 0], 'MatDef': MAT_CHROME}])
    create_scene('cat07_weapons_sci_03', [{'Type': SHAPE_SPHERE, 'Pos': [0, 0.2, 0], 'Scale': [0.2, 0.2, 0.2], 'MatDef': MAT_METAL}, {'Type': SHAPE_CONE, 'Pos': [0, 0.45, 0], 'Scale': [0.0, 0.1, 0.05], 'MatDef': MAT_EMISSIVE_RED}, {'Type': SHAPE_CONE, 'Pos': [0.25, 0.2, 0], 'Scale': [0.0, 0.1, 0.05], 'Rot': [0,0,-1.57], 'MatDef': MAT_METAL}, {'Type': SHAPE_CONE, 'Pos': [-0.25, 0.2, 0], 'Scale': [0.0, 0.1, 0.05], 'Rot': [0,0,1.57], 'MatDef': MAT_METAL}, {'Type': SHAPE_CONE, 'Pos': [0, 0.2, 0.25], 'Scale': [0.0, 0.1, 0.05], 'Rot': [-1.57,0,0], 'MatDef': MAT_METAL}, {'Type': SHAPE_CONE, 'Pos': [0, 0.2, -0.25], 'Scale': [0.0, 0.1, 0.05], 'Rot': [1.57,0,0], 'MatDef': MAT_METAL}])
    create_scene('cat07_weapons_sci_04', [{'Type': SHAPE_SPHERE, 'Pos': [0, 1.0, 0], 'Scale': [0.2, 0.2, 0.2], 'MatDef': MAT_PLASTIC_WHITE}, {'Type': SHAPE_TORUS, 'Pos': [0, 1.0, 0], 'Scale': [0.4, 0.02, 0], 'MatDef': MAT_METAL}, {'Type': SHAPE_CYLINDER, 'Pos': [0.3, 1.0, 0.3], 'Scale': [0.1, 0.02, 0.1], 'MatDef': MAT_PLASTIC_BLACK}, {'Type': SHAPE_CYLINDER, 'Pos': [-0.3, 1.0, 0.3], 'Scale': [0.1, 0.02, 0.1], 'MatDef': MAT_PLASTIC_BLACK}, {'Type': SHAPE_CYLINDER, 'Pos': [0.3, 1.0, -0.3], 'Scale': [0.1, 0.02, 0.1], 'MatDef': MAT_PLASTIC_BLACK}, {'Type': SHAPE_CYLINDER, 'Pos': [-0.3, 1.0, -0.3], 'Scale': [0.1, 0.02, 0.1], 'MatDef': MAT_PLASTIC_BLACK}])
    create_scene('cat07_weapons_sci_05', [{'Type': SHAPE_BOX, 'Pos': [0, 0, 0], 'Scale': [0.05, 0.1, 0.4], 'MatDef': MAT_PLASTIC_WHITE}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.05, 0.5], 'Scale': [0.04, 0.3, 0.04], 'Rot': [1.57, 0, 0], 'MatDef': MAT_EMISSIVE_BLUE}, {'Type': SHAPE_BOX, 'Pos': [0, -0.15, -0.2], 'Scale': [0.04, 0.1, 0.1], 'MatDef': MAT_METAL}])
    create_scene('cat07_weapons_sci_06', [{'Type': SHAPE_SPHERE, 'Pos': [0, 0.2, 0], 'Scale': [0.15, 0.15, 0.15], 'MatDef': MAT_METAL}, {'Type': SHAPE_TORUS, 'Pos': [0, 0.2, 0], 'Scale': [0.16, 0.02, 0], 'Rot': [0, 0, 0], 'MatDef': MAT_EMISSIVE_BLUE}, {'Type': SHAPE_TORUS, 'Pos': [0, 0.2, 0], 'Scale': [0.16, 0.02, 0], 'Rot': [1.57, 0, 0], 'MatDef': MAT_EMISSIVE_BLUE}])
    create_scene('cat07_weapons_sci_07', [{'Type': SHAPE_BOX, 'Pos': [0, 0, 0], 'Scale': [0.1, 0.05, 0.05], 'MatDef': MAT_METAL}, {'Type': SHAPE_BOX, 'Pos': [0.2, 0, 0], 'Scale': [0.4, 0.02, 0.01], 'MatDef': MAT_EMISSIVE_BLUE}, {'Type': SHAPE_BOX, 'Pos': [0.2, 0, 0.1], 'Scale': [0.3, 0.02, 0.01], 'Rot': [0, -0.2, 0], 'MatDef': MAT_EMISSIVE_BLUE}])
    create_scene('cat07_weapons_sci_08', [{'Type': SHAPE_SPHERE, 'Pos': [0, 0.5, 0], 'Scale': [0.3, 0.3, 0.3], 'MatDef': MAT_PLASTIC_WHITE}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.2, 0], 'Scale': [0.1, 0.2, 0.1], 'MatDef': MAT_METAL}, {'Type': SHAPE_CONE, 'Pos': [0, 0, 0], 'Scale': [0.0, 0.2, 0.4], 'MatDef': MAT_METAL}, {'Type': SHAPE_SPHERE, 'Pos': [0, 0.6, 0.25], 'Scale': [0.05, 0.05, 0.05], 'MatDef': MAT_EMISSIVE_ORANGE}])
    create_scene('cat07_weapons_sci_09', [{'Type': SHAPE_SPHERE, 'Pos': [0, 0, 0], 'Scale': [0.15, 0.15, 0.15], 'MatDef': MAT_PLASTIC_RED}, {'Type': SHAPE_CONE, 'Pos': [0, 0, 0.3], 'Scale': [0.0, 0.3, 0.05], 'Rot': [1.57, 0, 0], 'MatDef': MAT_METAL}, {'Type': SHAPE_CYLINDER, 'Pos': [0, -0.2, 0], 'Scale': [0.04, 0.15, 0.04], 'Rot': [0.2, 0, 0], 'MatDef': MAT_PLASTIC_RED}])
    create_scene('cat07_weapons_sci_10', [{'Type': SHAPE_HEXPRISM, 'Pos': [0, 0.1, 0], 'Scale': [0.5, 0.1, 0], 'MatDef': MAT_METAL}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.1, 0.4, 0.1], 'MatDef': MAT_CHROME}, {'Type': SHAPE_SPHERE, 'Pos': [0, 1.0, 0], 'Scale': [0.2, 0.2, 0.2], 'MatDef': MAT_EMISSIVE_BLUE}])

def gen_nature():
    create_scene('cat08_nature_01', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 1.0, 0], 'Scale': [0.2, 1.0, 0.2], 'MatDef': MAT_WOOD}, {'Type': SHAPE_SPHERE, 'Pos': [0, 2.5, 0], 'Scale': [1.0, 1.0, 1.0], 'MatDef': MAT_PLASTIC_GREEN}, {'Type': SHAPE_SPHERE, 'Pos': [0.8, 2.0, 0], 'Scale': [0.8, 0.8, 0.8], 'MatDef': MAT_PLASTIC_GREEN}, {'Type': SHAPE_SPHERE, 'Pos': [-0.8, 2.0, 0], 'Scale': [0.8, 0.8, 0.8], 'MatDef': MAT_PLASTIC_GREEN}])
    create_scene('cat08_nature_02', [{'Type': SHAPE_SPHERE, 'Pos': [0, 0.3, 0], 'Scale': [0.5, 0.3, 0.4], 'MatDef': MAT_STONE}, {'Type': SHAPE_SPHERE, 'Pos': [0.4, 0.2, 0.2], 'Scale': [0.3, 0.2, 0.3], 'MatDef': MAT_STONE}])
    create_scene('cat08_nature_03', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.3, 0], 'Scale': [0.1, 0.3, 0.1], 'MatDef': MAT_PLASTIC_WHITE}, {'Type': SHAPE_SPHERE, 'Pos': [0, 0.6, 0], 'Scale': [0.4, 0.2, 0.4], 'MatDef': MAT_PLASTIC_RED}])
    create_scene('cat08_nature_04', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.02, 0.5, 0.02], 'MatDef': MAT_PLASTIC_GREEN}, {'Type': SHAPE_SPHERE, 'Pos': [0, 1.0, 0], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_GOLD}, {'Type': SHAPE_SPHERE, 'Pos': [0.2, 1.0, 0], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_PLASTIC_RED}, {'Type': SHAPE_SPHERE, 'Pos': [-0.2, 1.0, 0], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_PLASTIC_RED}, {'Type': SHAPE_SPHERE, 'Pos': [0, 1.0, 0.2], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_PLASTIC_RED}, {'Type': SHAPE_SPHERE, 'Pos': [0, 1.0, -0.2], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_PLASTIC_RED}])
    create_scene('cat08_nature_05', [{'Type': SHAPE_SPHERE, 'Pos': [0, 0.3, 0], 'Scale': [0.5, 0.5, 0.5], 'MatDef': MAT_PLASTIC_GREEN}, {'Type': SHAPE_SPHERE, 'Pos': [0.4, 0.2, 0], 'Scale': [0.4, 0.4, 0.4], 'MatDef': MAT_PLASTIC_GREEN}, {'Type': SHAPE_SPHERE, 'Pos': [-0.3, 0.2, 0.3], 'Scale': [0.4, 0.4, 0.4], 'MatDef': MAT_PLASTIC_GREEN}])
    create_scene('cat08_nature_06', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.3, 0], 'Scale': [0.4, 0.3, 0.4], 'MatDef': MAT_WOOD}])
    create_scene('cat08_nature_07', [{'Type': SHAPE_CONE, 'Pos': [0, 0.5, 0], 'Scale': [0.0, 0.5, 0.2], 'MatDef': MAT_EMISSIVE_BLUE}, {'Type': SHAPE_CONE, 'Pos': [0.3, 0.3, 0], 'Scale': [0.0, 0.3, 0.1], 'Rot': [0,0,-0.5], 'MatDef': MAT_EMISSIVE_BLUE}, {'Type': SHAPE_CONE, 'Pos': [-0.2, 0.4, 0.1], 'Scale': [0.0, 0.4, 0.1], 'Rot': [0,0,0.3], 'MatDef': MAT_EMISSIVE_BLUE}])
    create_scene('cat08_nature_08', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.2, 0], 'Scale': [0.2, 1.0, 0.2], 'Rot': [0, 0, 1.57], 'MatDef': MAT_WOOD}])
    create_scene('cat08_nature_09', [{'Type': SHAPE_CAPSULE, 'Pos': [0, 0.8, 0], 'Scale': [0.2, 0.8, 0.2], 'MatDef': MAT_PLASTIC_GREEN}, {'Type': SHAPE_CAPSULE, 'Pos': [0.3, 0.8, 0], 'Scale': [0.1, 0.4, 0.1], 'Rot': [0,0,-0.5], 'MatDef': MAT_PLASTIC_GREEN}, {'Type': SHAPE_CAPSULE, 'Pos': [-0.3, 0.6, 0], 'Scale': [0.1, 0.3, 0.1], 'Rot': [0,0,0.5], 'MatDef': MAT_PLASTIC_GREEN}])
    create_scene('cat08_nature_10', [{'Type': SHAPE_CONE, 'Pos': [0, 0.2, 0], 'Scale': [0.0, 0.2, 0.02], 'MatDef': MAT_PLASTIC_GREEN}, {'Type': SHAPE_CONE, 'Pos': [0.1, 0.2, 0], 'Scale': [0.0, 0.2, 0.02], 'Rot': [0,0,-0.2], 'MatDef': MAT_PLASTIC_GREEN}, {'Type': SHAPE_CONE, 'Pos': [-0.1, 0.2, 0], 'Scale': [0.0, 0.2, 0.02], 'Rot': [0,0,0.2], 'MatDef': MAT_PLASTIC_GREEN}, {'Type': SHAPE_CONE, 'Pos': [0, 0.2, 0.1], 'Scale': [0.0, 0.2, 0.02], 'Rot': [0.2,0,0], 'MatDef': MAT_PLASTIC_GREEN}])

def gen_architecture():
    create_scene('cat09_arch_01', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 1.5, 0], 'Scale': [0.3, 1.5, 0.3], 'MatDef': MAT_STONE}, {'Type': SHAPE_BOX, 'Pos': [0, 0.1, 0], 'Scale': [0.4, 0.1, 0.4], 'MatDef': MAT_STONE}, {'Type': SHAPE_BOX, 'Pos': [0, 2.9, 0], 'Scale': [0.4, 0.1, 0.4], 'MatDef': MAT_STONE}])
    create_scene('cat09_arch_02', [{'Type': SHAPE_BOX, 'Pos': [-1.0, 1.5, 0], 'Scale': [0.3, 1.5, 0.3], 'MatDef': MAT_STONE}, {'Type': SHAPE_BOX, 'Pos': [1.0, 1.5, 0], 'Scale': [0.3, 1.5, 0.3], 'MatDef': MAT_STONE}, {'Type': SHAPE_TORUS, 'Pos': [0, 3.0, 0], 'Scale': [1.0, 0.3, 0], 'Rot': [1.57, 0, 0], 'MatDef': MAT_STONE}])
    create_scene('cat09_arch_03', [{'Type': SHAPE_BOX, 'Pos': [0, 0.1, 0], 'Scale': [1.0, 0.1, 0.3], 'MatDef': MAT_STONE}, {'Type': SHAPE_BOX, 'Pos': [0, 0.3, 0.3], 'Scale': [1.0, 0.1, 0.3], 'MatDef': MAT_STONE}, {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0.6], 'Scale': [1.0, 0.1, 0.3], 'MatDef': MAT_STONE}, {'Type': SHAPE_BOX, 'Pos': [0, 0.7, 0.9], 'Scale': [1.0, 0.1, 0.3], 'MatDef': MAT_STONE}])
    create_scene('cat09_arch_04', [{'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [2.0, 1.0, 0.2], 'MatDef': MAT_STONE}])
    create_scene('cat09_arch_05', [{'Type': SHAPE_BOX, 'Pos': [0, 0.1, 0], 'Scale': [2.0, 0.1, 0.8], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0.7], 'Scale': [2.0, 0.05, 0.05], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0, 0.5, -0.7], 'Scale': [2.0, 0.05, 0.05], 'MatDef': MAT_WOOD}])
    create_scene('cat09_arch_06', [{'Type': SHAPE_BOX, 'Pos': [0, 1.2, 0], 'Scale': [0.8, 1.2, 0.1], 'MatDef': MAT_WOOD}, {'Type': SHAPE_SPHERE, 'Pos': [0.6, 1.1, 0.1], 'Scale': [0.05, 0.05, 0.05], 'MatDef': MAT_GOLD}, {'Type': SHAPE_BOX, 'Pos': [0, 1.2, 0], 'Scale': [0.9, 1.3, 0.1], 'MatDef': MAT_STONE}])
    create_scene('cat09_arch_07', [{'Type': SHAPE_BOX, 'Pos': [0, 1.5, 0], 'Scale': [0.8, 0.8, 0.1], 'MatDef': MAT_GLASS}, {'Type': SHAPE_BOX, 'Pos': [0, 1.5, 0], 'Scale': [0.05, 0.8, 0.12], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0, 1.5, 0], 'Scale': [0.8, 0.05, 0.12], 'MatDef': MAT_WOOD}])
    create_scene('cat09_arch_08', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.2, 0], 'Scale': [1.0, 0.2, 1.0], 'MatDef': MAT_STONE}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.8, 0], 'Scale': [0.3, 0.8, 0.3], 'MatDef': MAT_STONE}, {'Type': SHAPE_SPHERE, 'Pos': [0, 1.6, 0], 'Scale': [0.4, 0.1, 0.4], 'MatDef': MAT_STONE}])
    create_scene('cat09_arch_09', [{'Type': SHAPE_BOX, 'Pos': [-0.8, 0.5, 0], 'Scale': [0.1, 0.5, 0.1], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0.8, 0.5, 0], 'Scale': [0.1, 0.5, 0.1], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0, 0.3, 0], 'Scale': [0.8, 0.05, 0.05], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0, 0.7, 0], 'Scale': [0.8, 0.05, 0.05], 'MatDef': MAT_WOOD}])
    create_scene('cat09_arch_10', [{'Type': SHAPE_BOX, 'Pos': [0, 1.5, 0], 'Scale': [0.3, 1.5, 0.3], 'MatDef': MAT_STONE}, {'Type': SHAPE_CONE, 'Pos': [0, 3.3, 0], 'Scale': [0.0, 0.3, 0.3], 'MatDef': MAT_GOLD}])

def gen_tools():
    create_scene('cat10_tools_01', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.03, 0.5, 0.03], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [0.15, 0.08, 0.08], 'MatDef': MAT_METAL}])
    create_scene('cat10_tools_02', [{'Type': SHAPE_BOX, 'Pos': [0, 0, 0], 'Scale': [0.04, 0.02, 0.4], 'MatDef': MAT_CHROME}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0, 0.4], 'Scale': [0.1, 0.02, 0.1], 'MatDef': MAT_CHROME}], camera={'Pos': [0.5, 0.5, 0], 'LookAt': [0, 0, 0], 'FOV': 50})
    create_scene('cat10_tools_03', [{'Type': SHAPE_BOX, 'Pos': [0, 0.2, 0], 'Scale': [0.05, 0.2, 0.05], 'MatDef': MAT_PLASTIC_RED}, {'Type': SHAPE_BOX, 'Pos': [0, 0.4, 0.1], 'Scale': [0.06, 0.08, 0.2], 'MatDef': MAT_PLASTIC_RED}, {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.4, 0.4], 'Scale': [0.02, 0.1, 0.02], 'Rot': [1.57, 0, 0], 'MatDef': MAT_METAL}])
    create_scene('cat10_tools_04', [{'Type': SHAPE_BOX, 'Pos': [0, 0, 0], 'Scale': [0.01, 0.1, 0.5], 'MatDef': MAT_METAL}, {'Type': SHAPE_BOX, 'Pos': [0, 0.05, -0.5], 'Scale': [0.03, 0.08, 0.1], 'MatDef': MAT_WOOD}])
    create_scene('cat10_tools_05', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0, 0], 'Scale': [0.03, 0.3, 0.03], 'MatDef': MAT_METAL}, {'Type': SHAPE_CYLINDER, 'Pos': [0, -0.3, 0], 'Scale': [0.05, 0.2, 0.05], 'MatDef': MAT_PLASTIC_BLUE}])
    create_scene('cat10_tools_06', [{'Type': SHAPE_BOX, 'Pos': [0.05, -0.2, 0], 'Scale': [0.02, 0.2, 0.02], 'MatDef': MAT_PLASTIC_RED}, {'Type': SHAPE_BOX, 'Pos': [-0.05, -0.2, 0], 'Scale': [0.02, 0.2, 0.02], 'MatDef': MAT_PLASTIC_RED}, {'Type': SHAPE_BOX, 'Pos': [0, 0.1, 0], 'Scale': [0.08, 0.1, 0.02], 'MatDef': MAT_METAL}])
    create_scene('cat10_tools_07', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.4, 0], 'Scale': [0.03, 0.4, 0.03], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0.1, 0.8, 0], 'Scale': [0.1, 0.1, 0.02], 'MatDef': MAT_METAL}])
    create_scene('cat10_tools_08', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.02, 0.6, 0.02], 'MatDef': MAT_WOOD}, {'Type': SHAPE_BOX, 'Pos': [0, -0.2, 0], 'Scale': [0.15, 0.2, 0.02], 'MatDef': MAT_METAL}])
    create_scene('cat10_tools_09', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0.4, 0], 'Scale': [0.03, 0.4, 0.03], 'MatDef': MAT_WOOD}, {'Type': SHAPE_CONE, 'Pos': [0.3, 0.8, 0], 'Scale': [0.0, 0.3, 0.03], 'Rot': [0,0,-1.57], 'MatDef': MAT_METAL}, {'Type': SHAPE_CONE, 'Pos': [-0.3, 0.8, 0], 'Scale': [0.0, 0.3, 0.03], 'Rot': [0,0,1.57], 'MatDef': MAT_METAL}])
    create_scene('cat10_tools_10', [{'Type': SHAPE_CYLINDER, 'Pos': [0, 0, 0], 'Scale': [0.02, 0.6, 0.02], 'MatDef': MAT_PLASTIC_RED}, {'Type': SHAPE_TORUS, 'Pos': [0, 0.6, 0], 'Scale': [0.05, 0.02, 0], 'MatDef': MAT_PLASTIC_RED}])

# --- BATCH 11: ELECTRONICS ---
def gen_electronics():
    # 1. Monitor
    create_scene('cat11_electronics_01', [
        {'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [0.8, 0.5, 0.05], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0.05], 'Scale': [0.75, 0.45, 0.01], 'MatDef': MAT_SCREEN},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.05, 0.5, 0.05], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_BOX, 'Pos': [0, 0.05, 0], 'Scale': [0.3, 0.05, 0.3], 'MatDef': MAT_PLASTIC_BLACK}
    ])
    # 2. Speaker
    create_scene('cat11_electronics_02', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.3, 0.5, 0.3], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.7, 0.3], 'Scale': [0.1, 0.1, 0.05], 'MatDef': MAT_PLASTIC_GREY},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.3, 0.3], 'Scale': [0.2, 0.2, 0.05], 'MatDef': MAT_PLASTIC_GREY}
    ])
    # 3. Radio
    create_scene('cat11_electronics_03', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.3, 0], 'Scale': [0.5, 0.3, 0.2], 'MatDef': MAT_WOOD},
        {'Type': SHAPE_CYLINDER, 'Pos': [0.3, 0.3, 0.2], 'Scale': [0.1, 0.02, 0.1], 'Rot': [1.57,0,0], 'MatDef': MAT_PLASTIC_GREY}, # Dial
        {'Type': SHAPE_BOX, 'Pos': [-0.2, 0.3, 0.2], 'Scale': [0.2, 0.15, 0.01], 'MatDef': MAT_PLASTIC_BLACK} # Speaker mesh
    ])
    # 4. Server
    create_scene('cat11_electronics_04', [
        {'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [0.3, 1.0, 0.4], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_BOX, 'Pos': [0, 1.8, 0.4], 'Scale': [0.25, 0.05, 0.01], 'MatDef': MAT_PLASTIC_GREY},
        {'Type': SHAPE_BOX, 'Pos': [0, 1.6, 0.4], 'Scale': [0.25, 0.05, 0.01], 'MatDef': MAT_PLASTIC_GREY},
        {'Type': SHAPE_BOX, 'Pos': [0, 1.4, 0.4], 'Scale': [0.25, 0.05, 0.01], 'MatDef': MAT_PLASTIC_GREY},
        {'Type': SHAPE_BOX, 'Pos': [0, 1.2, 0.4], 'Scale': [0.25, 0.05, 0.01], 'MatDef': MAT_PLASTIC_GREY},
        {'Type': SHAPE_SPHERE, 'Pos': [0.2, 1.8, 0.42], 'Scale': [0.01, 0.01, 0.01], 'MatDef': MAT_EMISSIVE_BLUE}
    ])
    # 5. Smartphone
    create_scene('cat11_electronics_05', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0, 0], 'Scale': [0.15, 0.01, 0.3], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_BOX, 'Pos': [0, 0.01, 0], 'Scale': [0.14, 0.005, 0.28], 'MatDef': MAT_SCREEN}
    ], camera={'Pos': [0.5, 0.5, 0.5], 'LookAt': [0, 0, 0], 'FOV': 60})
    # 6. Laptop
    create_scene('cat11_electronics_06', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0, 0], 'Scale': [0.4, 0.01, 0.3], 'MatDef': MAT_METAL}, # Base
        {'Type': SHAPE_BOX, 'Pos': [0, 0.3, -0.3], 'Scale': [0.4, 0.3, 0.01], 'MatDef': MAT_METAL}, # Lid
        {'Type': SHAPE_BOX, 'Pos': [0, 0.3, -0.29], 'Scale': [0.38, 0.28, 0.005], 'MatDef': MAT_SCREEN} # Screen
    ])
    # 7. Camera
    create_scene('cat11_electronics_07', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.3, 0], 'Scale': [0.2, 0.15, 0.1], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.3, 0.1], 'Scale': [0.1, 0.1, 0.1], 'Rot': [1.57,0,0], 'MatDef': MAT_PLASTIC_BLACK} # Lens
    ])
    # 8. Mouse
    create_scene('cat11_electronics_08', [
        {'Type': SHAPE_ROUNDBOX, 'Pos': [0, 0, 0], 'Scale': [0.1, 0.05, 0.15], 'MatDef': MAT_PLASTIC_WHITE}
    ], camera={'Pos': [0.5, 0.5, 0.5], 'LookAt': [0, 0, 0], 'FOV': 60})
    # 9. Keyboard
    create_scene('cat11_electronics_09', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0, 0], 'Scale': [0.5, 0.02, 0.2], 'MatDef': MAT_PLASTIC_GREY},
        {'Type': SHAPE_BOX, 'Pos': [0, 0.03, 0], 'Scale': [0.48, 0.01, 0.18], 'MatDef': MAT_PLASTIC_BLACK} # Keys
    ])
    # 10. Tablet
    create_scene('cat11_electronics_10', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0, 0], 'Scale': [0.3, 0.01, 0.4], 'MatDef': MAT_METAL},
        {'Type': SHAPE_BOX, 'Pos': [0, 0.01, 0], 'Scale': [0.28, 0.005, 0.38], 'MatDef': MAT_SCREEN}
    ])

# --- BATCH 12: VEHICLES (TOY) ---
def gen_vehicles():
    # 1. Car
    create_scene('cat12_vehicles_01', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.3, 0], 'Scale': [0.4, 0.2, 0.8], 'MatDef': MAT_PLASTIC_RED},
        {'Type': SHAPE_CYLINDER, 'Pos': [0.4, 0.1, 0.5], 'Scale': [0.15, 0.05, 0.15], 'Rot': [0,0,1.57], 'MatDef': MAT_RUBBER},
        {'Type': SHAPE_CYLINDER, 'Pos': [-0.4, 0.1, 0.5], 'Scale': [0.15, 0.05, 0.15], 'Rot': [0,0,1.57], 'MatDef': MAT_RUBBER},
        {'Type': SHAPE_CYLINDER, 'Pos': [0.4, 0.1, -0.5], 'Scale': [0.15, 0.05, 0.15], 'Rot': [0,0,1.57], 'MatDef': MAT_RUBBER},
        {'Type': SHAPE_CYLINDER, 'Pos': [-0.4, 0.1, -0.5], 'Scale': [0.15, 0.05, 0.15], 'Rot': [0,0,1.57], 'MatDef': MAT_RUBBER},
        {'Type': SHAPE_BOX, 'Pos': [0, 0.6, -0.1], 'Scale': [0.35, 0.15, 0.4], 'MatDef': MAT_GLASS}
    ])
    # 2. Truck
    create_scene('cat12_vehicles_02', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.4, -0.4], 'Scale': [0.4, 0.3, 0.6], 'MatDef': MAT_PLASTIC_BLUE}, # Trailer
        {'Type': SHAPE_BOX, 'Pos': [0, 0.3, 0.5], 'Scale': [0.4, 0.2, 0.3], 'MatDef': MAT_PLASTIC_RED}, # Cab
    ])
    # 3. Plane
    create_scene('cat12_vehicles_03', [
        {'Type': SHAPE_CAPSULE, 'Pos': [0, 0.5, 0], 'Scale': [0.2, 1.5, 0.2], 'Rot': [1.57,0,0], 'MatDef': MAT_PLASTIC_WHITE}, # Body
        {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0.2], 'Scale': [1.0, 0.05, 0.3], 'MatDef': MAT_PLASTIC_RED}, # Wings
        {'Type': SHAPE_BOX, 'Pos': [0, 0.5, -0.6], 'Scale': [0.4, 0.05, 0.2], 'MatDef': MAT_PLASTIC_RED}, # Tail
    ])
    # 4. Boat
    create_scene('cat12_vehicles_04', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.2, 0], 'Scale': [0.4, 0.2, 0.8], 'MatDef': MAT_WOOD},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.6, 0], 'Scale': [0.05, 0.6, 0.05], 'MatDef': MAT_WOOD}, # Mast
        {'Type': SHAPE_BOX, 'Pos': [0, 0.8, 0.2], 'Scale': [0.4, 0.4, 0.02], 'MatDef': MAT_PLASTIC_WHITE}, # Sail
    ])
    # 5. Train
    create_scene('cat12_vehicles_05', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.4, 0], 'Scale': [0.3, 0.8, 0.3], 'Rot': [1.57,0,0], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_BOX, 'Pos': [0, 0.6, -0.6], 'Scale': [0.35, 0.4, 0.3], 'MatDef': MAT_PLASTIC_RED},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.7, 0.6], 'Scale': [0.1, 0.3, 0.1], 'MatDef': MAT_PLASTIC_BLACK} # Chimney
    ])
    # 6. Tank
    create_scene('cat12_vehicles_06', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.3, 0], 'Scale': [0.5, 0.2, 0.6], 'MatDef': MAT_PLASTIC_GREEN},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.6, 0], 'Scale': [0.3, 0.2, 0.3], 'MatDef': MAT_PLASTIC_GREEN},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.6, 0.5], 'Scale': [0.05, 0.5, 0.05], 'Rot': [1.57,0,0], 'MatDef': MAT_PLASTIC_GREEN}
    ])
    # 7. Bus
    create_scene('cat12_vehicles_07', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.4, 0.4, 1.0], 'MatDef': MAT_PLASTIC_BLUE},
        {'Type': SHAPE_BOX, 'Pos': [0.4, 0.1, 0.6], 'Scale': [0.1, 0.2, 0.2], 'MatDef': MAT_PLASTIC_BLACK}, # Wheels embedded
    ])
    # 8. Helicopter
    create_scene('cat12_vehicles_08', [
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.5, 0], 'Scale': [0.3, 0.3, 0.4], 'MatDef': MAT_PLASTIC_RED},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, -0.5], 'Scale': [0.05, 0.5, 0.05], 'Rot': [1.57,0,0], 'MatDef': MAT_PLASTIC_RED},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.9, 0], 'Scale': [0.8, 0.02, 0.8], 'MatDef': MAT_PLASTIC_BLACK} # Rotor
    ])
    # 9. UFO
    create_scene('cat12_vehicles_09', [
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.5, 0], 'Scale': [0.8, 0.2, 0.8], 'MatDef': MAT_METAL},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.7, 0], 'Scale': [0.3, 0.3, 0.3], 'MatDef': MAT_GLASS}
    ])
    # 10. Rocket
    create_scene('cat12_vehicles_10', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 1.0, 0], 'Scale': [0.2, 1.0, 0.2], 'MatDef': MAT_PLASTIC_WHITE},
        {'Type': SHAPE_CONE, 'Pos': [0, 2.2, 0], 'Scale': [0.0, 0.4, 0.2], 'MatDef': MAT_PLASTIC_RED},
        {'Type': SHAPE_BOX, 'Pos': [0.3, 0.3, 0], 'Scale': [0.1, 0.3, 0.05], 'MatDef': MAT_PLASTIC_RED},
        {'Type': SHAPE_BOX, 'Pos': [-0.3, 0.3, 0], 'Scale': [0.1, 0.3, 0.05], 'MatDef': MAT_PLASTIC_RED}
    ])

# --- BATCH 13: SPORTS ---
def gen_sports():
    # 1. Soccer Ball
    create_scene('cat13_sports_01', [
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.5, 0], 'Scale': [0.5, 0.5, 0.5], 'MatDef': MAT_PLASTIC_WHITE}
    ])
    # 2. Baseball Bat
    create_scene('cat13_sports_02', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.05, 0.5, 0.05], 'MatDef': MAT_WOOD},
        {'Type': SHAPE_CONE, 'Pos': [0, 1.2, 0], 'Scale': [0.0, 0.5, 0.08], 'Rot': [3.14,0,0], 'MatDef': MAT_WOOD}
    ])
    # 3. Tennis Racket
    create_scene('cat13_sports_03', [
        {'Type': SHAPE_TORUS, 'Pos': [0, 1.0, 0], 'Scale': [0.3, 0.02, 0], 'Rot': [1.57,0,0], 'MatDef': MAT_PLASTIC_BLUE},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.3, 0], 'Scale': [0.03, 0.4, 0.03], 'MatDef': MAT_PLASTIC_BLACK}
    ])
    # 4. Dumbbell
    create_scene('cat13_sports_04', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.1, 0], 'Scale': [0.05, 0.4, 0.05], 'Rot': [0,0,1.57], 'MatDef': MAT_METAL},
        {'Type': SHAPE_HEXPRISM, 'Pos': [0.4, 0.1, 0], 'Scale': [0.15, 0.05, 0], 'Rot': [0,0,1.57], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_HEXPRISM, 'Pos': [-0.4, 0.1, 0], 'Scale': [0.15, 0.05, 0], 'Rot': [0,0,1.57], 'MatDef': MAT_PLASTIC_BLACK}
    ], camera={'Pos': [0.5, 0.5, 0.5], 'LookAt': [0, 0, 0], 'FOV': 60})
    # 5. Bowling Pin
    create_scene('cat13_sports_05', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.2, 0], 'Scale': [0.15, 0.2, 0.15], 'MatDef': MAT_PLASTIC_WHITE},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.5, 0], 'Scale': [0.15, 0.2, 0.15], 'MatDef': MAT_PLASTIC_WHITE},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.8, 0], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_PLASTIC_WHITE}
    ])
    # 6. Golf Club
    create_scene('cat13_sports_06', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 1.0, 0], 'Scale': [0.01, 1.0, 0.01], 'MatDef': MAT_METAL},
        {'Type': SHAPE_BOX, 'Pos': [0.1, 0, 0], 'Scale': [0.1, 0.05, 0.05], 'MatDef': MAT_METAL}
    ])
    # 7. Basketball
    create_scene('cat13_sports_07', [
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.5, 0], 'Scale': [0.5, 0.5, 0.5], 'MatDef': MAT_EMISSIVE_ORANGE}
    ])
    # 8. Goal Post
    create_scene('cat13_sports_08', [
        {'Type': SHAPE_CYLINDER, 'Pos': [-1.0, 1.0, 0], 'Scale': [0.05, 1.0, 0.05], 'MatDef': MAT_PLASTIC_WHITE},
        {'Type': SHAPE_CYLINDER, 'Pos': [1.0, 1.0, 0], 'Scale': [0.05, 1.0, 0.05], 'MatDef': MAT_PLASTIC_WHITE},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 2.0, 0], 'Scale': [0.05, 1.0, 0.05], 'Rot': [0,0,1.57], 'MatDef': MAT_PLASTIC_WHITE}
    ])
    # 9. Surfboard
    create_scene('cat13_sports_09', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.4, 1.0, 0.05], 'MatDef': MAT_PLASTIC_BLUE}
    ])
    # 10. Skateboard
    create_scene('cat13_sports_10', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.1, 0], 'Scale': [0.2, 0.02, 0.6], 'MatDef': MAT_WOOD},
        {'Type': SHAPE_CYLINDER, 'Pos': [0.1, 0.05, 0.4], 'Scale': [0.05, 0.02, 0.05], 'Rot': [0,0,1.57], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_CYLINDER, 'Pos': [-0.1, 0.05, 0.4], 'Scale': [0.05, 0.02, 0.05], 'Rot': [0,0,1.57], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_CYLINDER, 'Pos': [0.1, 0.05, -0.4], 'Scale': [0.05, 0.02, 0.05], 'Rot': [0,0,1.57], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_CYLINDER, 'Pos': [-0.1, 0.05, -0.4], 'Scale': [0.05, 0.02, 0.05], 'Rot': [0,0,1.57], 'MatDef': MAT_PLASTIC_BLACK}
    ])

# --- BATCH 14: DUNGEON PROPS ---
def gen_dungeon():
    # 1. Cage
    create_scene('cat14_dungeon_01', [
        {'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [0.8, 0.05, 0.8], 'MatDef': MAT_RUST}, # Top
        {'Type': SHAPE_BOX, 'Pos': [0, 0.0, 0], 'Scale': [0.8, 0.05, 0.8], 'MatDef': MAT_RUST}, # Bottom
        {'Type': SHAPE_CYLINDER, 'Pos': [0.7, 0.5, 0.7], 'Scale': [0.02, 0.5, 0.02], 'MatDef': MAT_RUST},
        {'Type': SHAPE_CYLINDER, 'Pos': [-0.7, 0.5, 0.7], 'Scale': [0.02, 0.5, 0.02], 'MatDef': MAT_RUST},
        {'Type': SHAPE_CYLINDER, 'Pos': [0.7, 0.5, -0.7], 'Scale': [0.02, 0.5, 0.02], 'MatDef': MAT_RUST},
        {'Type': SHAPE_CYLINDER, 'Pos': [-0.7, 0.5, -0.7], 'Scale': [0.02, 0.5, 0.02], 'MatDef': MAT_RUST},
        # Bars
        {'Type': SHAPE_CYLINDER, 'Pos': [0.0, 0.5, 0.7], 'Scale': [0.02, 0.5, 0.02], 'MatDef': MAT_RUST},
        {'Type': SHAPE_CYLINDER, 'Pos': [0.0, 0.5, -0.7], 'Scale': [0.02, 0.5, 0.02], 'MatDef': MAT_RUST},
    ])
    # 2. Chains
    create_scene('cat14_dungeon_02', [
        {'Type': SHAPE_TORUS, 'Pos': [0, 2.0, 0], 'Scale': [0.1, 0.02, 0], 'Rot': [1.57, 0, 0], 'MatDef': MAT_RUST},
        {'Type': SHAPE_TORUS, 'Pos': [0, 1.8, 0], 'Scale': [0.1, 0.02, 0], 'Rot': [0, 1.57, 0], 'MatDef': MAT_RUST},
        {'Type': SHAPE_TORUS, 'Pos': [0, 1.6, 0], 'Scale': [0.1, 0.02, 0], 'Rot': [1.57, 0, 0], 'MatDef': MAT_RUST},
        {'Type': SHAPE_TORUS, 'Pos': [0, 1.4, 0], 'Scale': [0.1, 0.02, 0], 'Rot': [0, 1.57, 0], 'MatDef': MAT_RUST},
    ])
    # 3. Altar
    create_scene('cat14_dungeon_03', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [1.0, 0.5, 0.6], 'MatDef': MAT_STONE},
        {'Type': SHAPE_BOX, 'Pos': [0, 1.05, 0], 'Scale': [1.1, 0.05, 0.7], 'MatDef': MAT_STONE}, # Top slab
        {'Type': SHAPE_SKULL if 'SHAPE_SKULL' in globals() else SHAPE_SPHERE, 'Pos': [0, 1.2, 0], 'Scale': [0.15, 0.15, 0.15], 'MatDef': MAT_BONE},
    ])
    # 4. Trap (Spikes)
    create_scene('cat14_dungeon_04', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.1, 0], 'Scale': [1.0, 0.1, 1.0], 'MatDef': MAT_STONE},
        {'Type': SHAPE_CONE, 'Pos': [0.5, 0.4, 0.5], 'Scale': [0.0, 0.3, 0.1], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CONE, 'Pos': [-0.5, 0.4, -0.5], 'Scale': [0.0, 0.3, 0.1], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CONE, 'Pos': [0.5, 0.4, -0.5], 'Scale': [0.0, 0.3, 0.1], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CONE, 'Pos': [-0.5, 0.4, 0.5], 'Scale': [0.0, 0.3, 0.1], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CONE, 'Pos': [0.0, 0.4, 0.0], 'Scale': [0.0, 0.3, 0.1], 'MatDef': MAT_METAL},
    ])
    # 5. Coffin
    create_scene('cat14_dungeon_05', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.3, 0], 'Scale': [0.5, 0.3, 1.0], 'MatDef': MAT_WOOD},
        {'Type': SHAPE_BOX, 'Pos': [0, 0.6, 0.2], 'Scale': [0.5, 0.05, 0.8], 'Rot': [-0.5, 0, 0], 'MatDef': MAT_WOOD}, # Lid open
    ])
    # 6. Iron Maiden
    create_scene('cat14_dungeon_06', [
        {'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [0.5, 1.0, 0.4], 'MatDef': MAT_METAL},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 1.8, 0.4], 'Scale': [0.2, 0.2, 0.2], 'MatDef': MAT_METAL}, # Face
    ])
    # 7. Gargoyle (Abstract)
    create_scene('cat14_dungeon_07', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.3, 0.5, 0.3], 'MatDef': MAT_STONE},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 1.2, 0], 'Scale': [0.3, 0.3, 0.3], 'MatDef': MAT_STONE},
        {'Type': SHAPE_CONE, 'Pos': [0.3, 1.3, 0], 'Scale': [0.0, 0.2, 0.1], 'Rot': [0,0,-1.0], 'MatDef': MAT_STONE}, # Ear
        {'Type': SHAPE_CONE, 'Pos': [-0.3, 1.3, 0], 'Scale': [0.0, 0.2, 0.1], 'Rot': [0,0,1.0], 'MatDef': MAT_STONE}, # Ear
    ])
    # 8. Crystal Ball
    create_scene('cat14_dungeon_08', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.2, 0], 'Scale': [0.2, 0.2, 0.2], 'MatDef': MAT_GOLD},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.6, 0], 'Scale': [0.3, 0.3, 0.3], 'MatDef': MAT_GLASS},
    ])
    # 9. Scroll
    create_scene('cat14_dungeon_09', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.1, 0.3], 'Scale': [0.05, 0.1, 0.05], 'Rot': [0,0,1.57], 'MatDef': MAT_WOOD}, # Roll
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.1, -0.3], 'Scale': [0.05, 0.1, 0.05], 'Rot': [0,0,1.57], 'MatDef': MAT_WOOD}, # Roll
        {'Type': SHAPE_BOX, 'Pos': [0, 0.05, 0], 'Scale': [0.2, 0.01, 0.3], 'MatDef': MAT_PLASTIC_WHITE}, # Paper
    ])
    # 10. Potion
    create_scene('cat14_dungeon_10', [
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.2, 0], 'Scale': [0.2, 0.2, 0.2], 'MatDef': MAT_GLASS},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.08, 0.1, 0.08], 'MatDef': MAT_GLASS},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.2, 0], 'Scale': [0.18, 0.18, 0.18], 'MatDef': MAT_EMISSIVE_RED}, # Liquid
    ])

# --- BATCH 15: LAB EQUIPMENT ---
def gen_lab():
    # 1. Beaker
    create_scene('cat15_lab_01', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.4, 0], 'Scale': [0.2, 0.4, 0.2], 'MatDef': MAT_GLASS},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.2, 0], 'Scale': [0.18, 0.2, 0.18], 'MatDef': MAT_PLASTIC_BLUE}, # Liquid
    ])
    # 2. Microscope
    create_scene('cat15_lab_02', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.1, 0], 'Scale': [0.3, 0.1, 0.4], 'MatDef': MAT_PLASTIC_WHITE},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, -0.2], 'Scale': [0.05, 0.4, 0.05], 'MatDef': MAT_METAL}, # Arm
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.6, 0.1], 'Scale': [0.05, 0.3, 0.05], 'Rot': [0.5, 0, 0], 'MatDef': MAT_PLASTIC_WHITE}, # Tube
    ])
    # 3. Vial
    create_scene('cat15_lab_03', [
        {'Type': SHAPE_CAPSULE, 'Pos': [0, 0.3, 0], 'Scale': [0.1, 0.3, 0.1], 'MatDef': MAT_GLASS},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.65, 0], 'Scale': [0.1, 0.05, 0.1], 'MatDef': MAT_RUBBER}, # Cork
    ])
    # 4. Bunsen Burner
    create_scene('cat15_lab_04', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.1, 0], 'Scale': [0.2, 0.1, 0.2], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.4, 0], 'Scale': [0.05, 0.2, 0.05], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CONE, 'Pos': [0, 0.7, 0], 'Scale': [0.0, 0.1, 0.05], 'MatDef': MAT_EMISSIVE_BLUE}, # Flame
    ])
    # 5. Flask
    create_scene('cat15_lab_05', [
        {'Type': SHAPE_CONE, 'Pos': [0, 0.3, 0], 'Scale': [0.0, 0.3, 0.3], 'MatDef': MAT_GLASS},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.7, 0], 'Scale': [0.08, 0.2, 0.08], 'MatDef': MAT_GLASS},
    ])
    # 6. Test Tube Rack
    create_scene('cat15_lab_06', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.1, 0], 'Scale': [0.6, 0.1, 0.2], 'MatDef': MAT_WOOD},
        {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.6, 0.05, 0.2], 'MatDef': MAT_WOOD},
        {'Type': SHAPE_CYLINDER, 'Pos': [0.5, 0.3, 0], 'Scale': [0.05, 0.3, 0.05], 'MatDef': MAT_WOOD},
        {'Type': SHAPE_CYLINDER, 'Pos': [-0.5, 0.3, 0], 'Scale': [0.05, 0.3, 0.05], 'MatDef': MAT_WOOD},
        {'Type': SHAPE_CAPSULE, 'Pos': [0.2, 0.4, 0], 'Scale': [0.05, 0.4, 0.05], 'MatDef': MAT_GLASS},
        {'Type': SHAPE_CAPSULE, 'Pos': [-0.2, 0.4, 0], 'Scale': [0.05, 0.4, 0.05], 'MatDef': MAT_GLASS},
    ])
    # 7. Pipette
    create_scene('cat15_lab_07', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.02, 0.5, 0.02], 'MatDef': MAT_GLASS},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 1.0, 0], 'Scale': [0.05, 0.08, 0.05], 'MatDef': MAT_RUBBER},
    ])
    # 8. Scale
    create_scene('cat15_lab_08', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.1, 0], 'Scale': [0.4, 0.1, 0.4], 'MatDef': MAT_PLASTIC_WHITE},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.25, 0], 'Scale': [0.3, 0.05, 0.3], 'MatDef': MAT_METAL}, # Pan
        {'Type': SHAPE_BOX, 'Pos': [0, 0.1, 0.4], 'Scale': [0.2, 0.05, 0.1], 'MatDef': MAT_SCREEN}, # Display
    ])
    # 9. Centrifuge
    create_scene('cat15_lab_09', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.3, 0], 'Scale': [0.5, 0.3, 0.5], 'MatDef': MAT_PLASTIC_WHITE},
        {'Type': SHAPE_CONE, 'Pos': [0, 0.7, 0], 'Scale': [0.0, 0.2, 0.5], 'MatDef': MAT_PLASTIC_GREY}, # Lid
    ])
    # 10. Petri Dish
    create_scene('cat15_lab_10', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.05, 0], 'Scale': [0.3, 0.05, 0.3], 'MatDef': MAT_GLASS},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.02, 0], 'Scale': [0.28, 0.01, 0.28], 'MatDef': MAT_PLASTIC_GREEN}, # Agar
    ])

# --- BATCH 16: MUSICAL INSTRUMENTS ---
def gen_instruments():
    # 1. Drum
    create_scene('cat16_music_01', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.5, 0.4, 0.5], 'MatDef': MAT_WOOD},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.9, 0], 'Scale': [0.48, 0.01, 0.48], 'MatDef': MAT_PLASTIC_WHITE}, # Skin
        {'Type': SHAPE_TORUS, 'Pos': [0, 0.9, 0], 'Scale': [0.5, 0.02, 0], 'MatDef': MAT_METAL}, # Rim
    ])
    # 2. Guitar
    create_scene('cat16_music_02', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.4, 0.5, 0.1], 'MatDef': MAT_WOOD}, # Body
        {'Type': SHAPE_BOX, 'Pos': [0, 1.2, 0], 'Scale': [0.08, 0.6, 0.02], 'MatDef': MAT_WOOD}, # Neck
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0.11], 'Scale': [0.15, 0.01, 0.15], 'MatDef': MAT_PLASTIC_BLACK}, # Sound hole
    ])
    # 3. Flute
    create_scene('cat16_music_03', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.02, 0.8, 0.02], 'MatDef': MAT_METAL},
    ])
    # 4. Keyboard/Piano Keys
    create_scene('cat16_music_04', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.8, 0.05, 0.2], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_BOX, 'Pos': [-0.7, 0.55, 0.1], 'Scale': [0.04, 0.02, 0.1], 'MatDef': MAT_PLASTIC_WHITE},
        {'Type': SHAPE_BOX, 'Pos': [-0.6, 0.55, 0.1], 'Scale': [0.04, 0.02, 0.1], 'MatDef': MAT_PLASTIC_WHITE},
        {'Type': SHAPE_BOX, 'Pos': [-0.5, 0.55, 0.1], 'Scale': [0.04, 0.02, 0.1], 'MatDef': MAT_PLASTIC_WHITE},
    ])
    # 5. Trumpet
    create_scene('cat16_music_05', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0, 0], 'Scale': [0.02, 0.6, 0.02], 'Rot': [1.57, 0, 0], 'MatDef': MAT_GOLD},
        {'Type': SHAPE_CONE, 'Pos': [0, 0, 0.6], 'Scale': [0.0, 0.2, 0.15], 'Rot': [1.57, 0, 0], 'MatDef': MAT_GOLD},
    ])
    # 6. Violin
    create_scene('cat16_music_06', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.4, 0], 'Scale': [0.3, 0.4, 0.08], 'MatDef': MAT_WOOD},
        {'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [0.05, 0.4, 0.02], 'MatDef': MAT_WOOD}, # Neck
    ])
    # 7. Cymbals
    create_scene('cat16_music_07', [
        {'Type': SHAPE_CONE, 'Pos': [0, 0.5, 0], 'Scale': [0.0, 0.05, 0.4], 'MatDef': MAT_GOLD},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.25, 0], 'Scale': [0.02, 0.25, 0.02], 'MatDef': MAT_METAL}, # Stand
    ])
    # 8. Maracas
    create_scene('cat16_music_08', [
        {'Type': SHAPE_SPHERE, 'Pos': [0.2, 0.5, 0], 'Scale': [0.15, 0.15, 0.15], 'MatDef': MAT_PLASTIC_RED},
        {'Type': SHAPE_CYLINDER, 'Pos': [0.2, 0.2, 0], 'Scale': [0.03, 0.15, 0.03], 'MatDef': MAT_WOOD},
        {'Type': SHAPE_SPHERE, 'Pos': [-0.2, 0.5, 0], 'Scale': [0.15, 0.15, 0.15], 'MatDef': MAT_PLASTIC_RED},
        {'Type': SHAPE_CYLINDER, 'Pos': [-0.2, 0.2, 0], 'Scale': [0.03, 0.15, 0.03], 'MatDef': MAT_WOOD},
    ])
    # 9. Harp
    create_scene('cat16_music_09', [
        {'Type': SHAPE_TORUS, 'Pos': [0, 0.8, 0], 'Scale': [0.5, 0.05, 0], 'MatDef': MAT_WOOD}, # Frame approx
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.8, 0], 'Scale': [0.01, 0.5, 0.01], 'MatDef': MAT_METAL}, # String
    ])
    # 10. Microphone
    create_scene('cat16_music_10', [
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.6, 0], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.3, 0], 'Scale': [0.05, 0.2, 0.05], 'MatDef': MAT_PLASTIC_BLACK},
    ])

# --- BATCH 17: ABSTRACT ART ---
def gen_art():
    # 1. Loop
    create_scene('cat17_art_01', [
        {'Type': SHAPE_TORUS, 'Pos': [0, 0.5, 0], 'Scale': [0.5, 0.1, 0], 'Rot': [0.5, 0.5, 0], 'MatDef': MAT_CHROME}
    ])
    # 2. Floating Spheres
    create_scene('cat17_art_02', [
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.2, 0], 'Scale': [0.2, 0.2, 0.2], 'MatDef': MAT_PLASTIC_RED},
        {'Type': SHAPE_SPHERE, 'Pos': [0.4, 0.6, 0], 'Scale': [0.3, 0.3, 0.3], 'MatDef': MAT_PLASTIC_BLUE},
        {'Type': SHAPE_SPHERE, 'Pos': [-0.3, 0.9, 0.2], 'Scale': [0.25, 0.25, 0.25], 'MatDef': MAT_GOLD},
    ])
    # 3. Cubic Cluster
    create_scene('cat17_art_03', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.3, 0.3, 0.3], 'Rot': [0.5, 0.5, 0], 'MatDef': MAT_PLASTIC_WHITE},
        {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.3, 0.3, 0.3], 'Rot': [0.8, 0.2, 0.5], 'MatDef': MAT_GLASS},
    ])
    # 4. Totem
    create_scene('cat17_art_04', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.2, 0], 'Scale': [0.3, 0.2, 0.3], 'MatDef': MAT_STONE},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.6, 0], 'Scale': [0.25, 0.25, 0.25], 'MatDef': MAT_GOLD},
        {'Type': SHAPE_CONE, 'Pos': [0, 1.0, 0], 'Scale': [0.0, 0.3, 0.2], 'MatDef': MAT_STONE},
    ])
    # 5. Fractal-ish
    create_scene('cat17_art_05', [
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.5, 0], 'Scale': [0.4, 0.4, 0.4], 'MatDef': MAT_CHROME},
        {'Type': SHAPE_SPHERE, 'Pos': [0.5, 0.5, 0], 'Scale': [0.2, 0.2, 0.2], 'MatDef': MAT_CHROME},
        {'Type': SHAPE_SPHERE, 'Pos': [-0.5, 0.5, 0], 'Scale': [0.2, 0.2, 0.2], 'MatDef': MAT_CHROME},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.9, 0], 'Scale': [0.2, 0.2, 0.2], 'MatDef': MAT_CHROME},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.1, 0], 'Scale': [0.2, 0.2, 0.2], 'MatDef': MAT_CHROME},
    ])
    # 6. Rings
    create_scene('cat17_art_06', [
        {'Type': SHAPE_TORUS, 'Pos': [0, 0.5, 0], 'Scale': [0.5, 0.02, 0], 'Rot': [0, 0, 0], 'MatDef': MAT_EMISSIVE_BLUE},
        {'Type': SHAPE_TORUS, 'Pos': [0, 0.5, 0], 'Scale': [0.4, 0.02, 0], 'Rot': [0.5, 0, 0], 'MatDef': MAT_EMISSIVE_ORANGE},
        {'Type': SHAPE_TORUS, 'Pos': [0, 0.5, 0], 'Scale': [0.3, 0.02, 0], 'Rot': [1.0, 0, 0], 'MatDef': MAT_EMISSIVE_RED},
    ])
    # 7. Monolith
    create_scene('cat17_art_07', [
        {'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [0.4, 1.0, 0.1], 'MatDef': MAT_PLASTIC_BLACK}
    ])
    # 8. Cage Sphere
    create_scene('cat17_art_08', [
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.5, 0], 'Scale': [0.4, 0.4, 0.4], 'MatDef': MAT_EMISSIVE_BLUE},
        {'Type': SHAPE_TORUS, 'Pos': [0, 0.5, 0], 'Scale': [0.5, 0.02, 0], 'Rot': [0, 0, 0], 'MatDef': MAT_METAL},
        {'Type': SHAPE_TORUS, 'Pos': [0, 0.5, 0], 'Scale': [0.5, 0.02, 0], 'Rot': [1.57, 0, 0], 'MatDef': MAT_METAL},
        {'Type': SHAPE_TORUS, 'Pos': [0, 0.5, 0], 'Scale': [0.5, 0.02, 0], 'Rot': [0, 1.57, 0], 'MatDef': MAT_METAL},
    ])
    # 9. Spikes
    create_scene('cat17_art_09', [
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.5, 0], 'Scale': [0.3, 0.3, 0.3], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CONE, 'Pos': [0, 0.9, 0], 'Scale': [0.0, 0.3, 0.05], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CONE, 'Pos': [0.4, 0.5, 0], 'Scale': [0.0, 0.3, 0.05], 'Rot': [0,0,-1.57], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CONE, 'Pos': [-0.4, 0.5, 0], 'Scale': [0.0, 0.3, 0.05], 'Rot': [0,0,1.57], 'MatDef': MAT_METAL},
    ])
    # 10. Balance
    create_scene('cat17_art_10', [
        {'Type': SHAPE_CONE, 'Pos': [0, 0.0, 0], 'Scale': [0.0, 0.5, 0.2], 'MatDef': MAT_STONE}, # Base
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.6, 0], 'Scale': [0.2, 0.2, 0.2], 'MatDef': MAT_CHROME},
        {'Type': SHAPE_BOX, 'Pos': [0, 0.9, 0], 'Scale': [0.1, 0.1, 0.1], 'Rot': [0.5, 0.5, 0.5], 'MatDef': MAT_GOLD},
    ])

# --- BATCH 18: ANCIENT ARTIFACTS ---
def gen_artifacts():
    # 1. Vase (Greek)
    create_scene('cat18_ancient_01', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.2, 0], 'Scale': [0.15, 0.2, 0.15], 'MatDef': MAT_RUST},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.5, 0], 'Scale': [0.3, 0.3, 0.3], 'MatDef': MAT_RUST},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.9, 0], 'Scale': [0.1, 0.2, 0.1], 'MatDef': MAT_RUST},
    ])
    # 2. Pyramid
    create_scene('cat18_ancient_02', [
        {'Type': SHAPE_CONE, 'Pos': [0, 0.5, 0], 'Scale': [0.0, 0.5, 0.7], 'MatDef': MAT_STONE}, # Approx pyramid with cone
    ])
    # 3. Totem
    create_scene('cat18_ancient_03', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.3, 0], 'Scale': [0.2, 0.3, 0.2], 'MatDef': MAT_WOOD},
        {'Type': SHAPE_BOX, 'Pos': [0, 0.8, 0], 'Scale': [0.3, 0.2, 0.2], 'MatDef': MAT_WOOD}, # Wings
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 1.2, 0], 'Scale': [0.15, 0.2, 0.15], 'MatDef': MAT_WOOD}, # Head
    ])
    # 4. Obelisk
    create_scene('cat18_ancient_04', [
        {'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [0.2, 1.0, 0.2], 'MatDef': MAT_STONE},
        {'Type': SHAPE_CONE, 'Pos': [0, 2.1, 0], 'Scale': [0.0, 0.2, 0.2], 'MatDef': MAT_GOLD},
    ])
    # 5. Sarcophagus
    create_scene('cat18_ancient_05', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.3, 0], 'Scale': [0.4, 0.3, 1.0], 'MatDef': MAT_GOLD},
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.6, 0.6], 'Scale': [0.3, 0.2, 0.3], 'MatDef': MAT_GOLD}, # Head
    ])
    # 6. Column Ruin
    create_scene('cat18_ancient_06', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.3, 0.5, 0.3], 'MatDef': MAT_STONE},
        {'Type': SHAPE_BOX, 'Pos': [0.5, 0.1, 0.5], 'Scale': [0.2, 0.1, 0.3], 'Rot': [0.5, 0.5, 0], 'MatDef': MAT_STONE}, # Debris
    ])
    # 7. Tablet
    create_scene('cat18_ancient_07', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.6, 0.8, 0.1], 'MatDef': MAT_STONE},
    ])
    # 8. Bowl
    create_scene('cat18_ancient_08', [
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.2, 0], 'Scale': [0.4, 0.2, 0.4], 'MatDef': MAT_RUST},
    ])
    # 9. Dagger (Ancient)
    create_scene('cat18_ancient_09', [
        {'Type': SHAPE_CONE, 'Pos': [0, 0.5, 0], 'Scale': [0.0, 0.5, 0.1], 'MatDef': MAT_RUST}, # Blade
        {'Type': SHAPE_CYLINDER, 'Pos': [0, -0.2, 0], 'Scale': [0.03, 0.2, 0.03], 'MatDef': MAT_WOOD}, # Hilt
    ])
    # 10. Coin
    create_scene('cat18_ancient_10', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.05, 0], 'Scale': [0.3, 0.05, 0.3], 'MatDef': MAT_GOLD},
    ])

# --- BATCH 19: SPACE STRUCTURES ---
def gen_space():
    # 1. Satellite
    create_scene('cat19_space_01', [
        {'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [0.3, 0.3, 0.3], 'MatDef': MAT_GOLD},
        {'Type': SHAPE_BOX, 'Pos': [0.8, 1.0, 0], 'Scale': [0.5, 0.02, 0.2], 'MatDef': MAT_PLASTIC_BLUE}, # Panel
        {'Type': SHAPE_BOX, 'Pos': [-0.8, 1.0, 0], 'Scale': [0.5, 0.02, 0.2], 'MatDef': MAT_PLASTIC_BLUE}, # Panel
    ])
    # 2. Antenna
    create_scene('cat19_space_02', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 1.0, 0], 'Scale': [0.05, 1.0, 0.05], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CONE, 'Pos': [0, 2.0, 0], 'Scale': [0.0, 0.2, 0.5], 'Rot': [3.14, 0, 0], 'MatDef': MAT_METAL}, # Dish
    ])
    # 3. Solar Panel Array
    create_scene('cat19_space_03', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.1, 0.5, 0.1], 'MatDef': MAT_METAL},
        {'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [1.0, 0.5, 0.05], 'Rot': [0.5, 0, 0], 'MatDef': MAT_PLASTIC_BLUE},
    ])
    # 4. Rocket Engine
    create_scene('cat19_space_04', [
        {'Type': SHAPE_CONE, 'Pos': [0, 0.5, 0], 'Scale': [0.0, 0.5, 0.4], 'Rot': [3.14, 0, 0], 'MatDef': MAT_METAL},
        {'Type': SHAPE_TORUS, 'Pos': [0, 0.2, 0], 'Scale': [0.45, 0.05, 0], 'Rot': [1.57, 0, 0], 'MatDef': MAT_METAL},
    ])
    # 5. Space Station Hub
    create_scene('cat19_space_05', [
        {'Type': SHAPE_SPHERE, 'Pos': [0, 1.0, 0], 'Scale': [0.5, 0.5, 0.5], 'MatDef': MAT_PLASTIC_WHITE},
        {'Type': SHAPE_CYLINDER, 'Pos': [0.8, 1.0, 0], 'Scale': [0.1, 0.2, 0.2], 'Rot': [0, 0, 1.57], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CYLINDER, 'Pos': [-0.8, 1.0, 0], 'Scale': [0.1, 0.2, 0.2], 'Rot': [0, 0, 1.57], 'MatDef': MAT_METAL},
    ])
    # 6. Rover Wheel
    create_scene('cat19_space_06', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.3, 0], 'Scale': [0.3, 0.1, 0.3], 'Rot': [1.57, 0, 0], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.3, 0], 'Scale': [0.32, 0.02, 0.32], 'Rot': [1.57, 0, 0], 'MatDef': MAT_RUBBER}, # Tread
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.3, 0], 'Scale': [0.32, 0.02, 0.32], 'Rot': [1.57, 0, 0], 'MatDef': MAT_RUBBER},
    ])
    # 7. Landing Pad
    create_scene('cat19_space_07', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.1, 0], 'Scale': [1.0, 0.1, 1.0], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.1, 0], 'Scale': [0.8, 0.12, 0.8], 'MatDef': MAT_PLASTIC_GREY},
    ])
    # 8. Probe
    create_scene('cat19_space_08', [
        {'Type': SHAPE_SPHERE, 'Pos': [0, 0.5, 0], 'Scale': [0.3, 0.3, 0.3], 'MatDef': MAT_GOLD},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.8, 0], 'Scale': [0.02, 0.5, 0.02], 'MatDef': MAT_METAL}, # Antenna
    ])
    # 9. Docking Port
    create_scene('cat19_space_09', [
        {'Type': SHAPE_TORUS, 'Pos': [0, 0.5, 0], 'Scale': [0.5, 0.1, 0], 'Rot': [1.57, 0, 0], 'MatDef': MAT_METAL},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.4, 0.1, 0.4], 'Rot': [1.57, 0, 0], 'MatDef': MAT_PLASTIC_BLACK},
    ])
    # 10. Fuel Tank
    create_scene('cat19_space_10', [
        {'Type': SHAPE_CAPSULE, 'Pos': [0, 1.0, 0], 'Scale': [0.4, 2.0, 0.4], 'MatDef': MAT_PLASTIC_ORANGE if 'MAT_PLASTIC_ORANGE' in globals() else MAT_PLASTIC_RED},
    ])

# --- BATCH 20: ROBOTICS ---
def gen_robotics():
    # 1. Robot Arm
    create_scene('cat20_robotics_01', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.2, 0], 'Scale': [0.3, 0.2, 0.3], 'MatDef': MAT_METAL}, # Base
        {'Type': SHAPE_BOX, 'Pos': [0, 0.8, 0], 'Scale': [0.1, 0.4, 0.1], 'Rot': [0.2, 0, 0], 'MatDef': MAT_PLASTIC_WHITE}, # Arm 1
        {'Type': SHAPE_SPHERE, 'Pos': [0, 1.2, 0.1], 'Scale': [0.15, 0.15, 0.15], 'MatDef': MAT_METAL}, # Joint
        {'Type': SHAPE_BOX, 'Pos': [0, 1.6, 0.2], 'Scale': [0.08, 0.4, 0.08], 'Rot': [0.4, 0, 0], 'MatDef': MAT_PLASTIC_WHITE}, # Arm 2
    ])
    # 2. Robot Head
    create_scene('cat20_robotics_02', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.5, 0], 'Scale': [0.3, 0.4, 0.3], 'MatDef': MAT_PLASTIC_WHITE},
        {'Type': SHAPE_SPHERE, 'Pos': [0.15, 0.6, 0.3], 'Scale': [0.08, 0.08, 0.05], 'MatDef': MAT_EMISSIVE_BLUE}, # Eye
        {'Type': SHAPE_SPHERE, 'Pos': [-0.15, 0.6, 0.3], 'Scale': [0.08, 0.08, 0.05], 'MatDef': MAT_EMISSIVE_BLUE}, # Eye
    ])
    # 3. Gear
    create_scene('cat20_robotics_03', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.1, 0], 'Scale': [0.5, 0.1, 0.5], 'MatDef': MAT_METAL},
        # Teeth (Simplification: Cubes around)
        {'Type': SHAPE_BOX, 'Pos': [0.5, 0.1, 0], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_METAL},
        {'Type': SHAPE_BOX, 'Pos': [-0.5, 0.1, 0], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_METAL},
        {'Type': SHAPE_BOX, 'Pos': [0, 0.1, 0.5], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_METAL},
        {'Type': SHAPE_BOX, 'Pos': [0, 0.1, -0.5], 'Scale': [0.1, 0.1, 0.1], 'MatDef': MAT_METAL},
    ])
    # 4. Robot Leg
    create_scene('cat20_robotics_04', [
        {'Type': SHAPE_BOX, 'Pos': [0, 1.0, 0], 'Scale': [0.15, 0.5, 0.2], 'MatDef': MAT_PLASTIC_GREY},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.1, 0.1, 0.2], 'Rot': [1.57, 0, 0], 'MatDef': MAT_METAL}, # Joint
        {'Type': SHAPE_BOX, 'Pos': [0, 0.2, 0.1], 'Scale': [0.1, 0.4, 0.15], 'Rot': [-0.3, 0, 0], 'MatDef': MAT_PLASTIC_GREY},
    ])
    # 5. Microchip
    create_scene('cat20_robotics_05', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.05, 0], 'Scale': [0.4, 0.05, 0.4], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_BOX, 'Pos': [0.4, 0.05, 0], 'Scale': [0.1, 0.02, 0.05], 'MatDef': MAT_METAL}, # Pin
        {'Type': SHAPE_BOX, 'Pos': [-0.4, 0.05, 0], 'Scale': [0.1, 0.02, 0.05], 'MatDef': MAT_METAL}, # Pin
    ])
    # 6. Servo Motor
    create_scene('cat20_robotics_06', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.2, 0], 'Scale': [0.3, 0.2, 0.4], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.45, 0.2], 'Scale': [0.1, 0.05, 0.1], 'MatDef': MAT_PLASTIC_WHITE}, # Gear head
    ])
    # 7. Battery
    create_scene('cat20_robotics_07', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.5, 0], 'Scale': [0.2, 0.5, 0.2], 'MatDef': MAT_PLASTIC_BLACK},
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 1.05, 0], 'Scale': [0.05, 0.05, 0.05], 'MatDef': MAT_METAL}, # Positive terminal
    ])
    # 8. Sensor
    create_scene('cat20_robotics_08', [
        {'Type': SHAPE_BOX, 'Pos': [0, 0.1, 0], 'Scale': [0.2, 0.1, 0.1], 'MatDef': MAT_PLASTIC_BLUE},
        {'Type': SHAPE_CYLINDER, 'Pos': [0.1, 0.1, 0.1], 'Scale': [0.05, 0.05, 0.05], 'Rot': [1.57, 0, 0], 'MatDef': MAT_METAL}, # Receiver
        {'Type': SHAPE_CYLINDER, 'Pos': [-0.1, 0.1, 0.1], 'Scale': [0.05, 0.05, 0.05], 'Rot': [1.57, 0, 0], 'MatDef': MAT_METAL}, # Transmitter
    ])
    # 9. Piston
    create_scene('cat20_robotics_09', [
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.4, 0], 'Scale': [0.1, 0.4, 0.1], 'MatDef': MAT_METAL}, # Housing
        {'Type': SHAPE_CYLINDER, 'Pos': [0, 0.8, 0], 'Scale': [0.05, 0.4, 0.05], 'MatDef': MAT_CHROME}, # Rod
    ])
    # 10. Wire Bundle
    create_scene('cat20_robotics_10', [
        {'Type': SHAPE_TORUS, 'Pos': [0, 0.2, 0], 'Scale': [0.3, 0.03, 0], 'Rot': [0.5, 0, 0], 'MatDef': MAT_PLASTIC_RED},
        {'Type': SHAPE_TORUS, 'Pos': [0, 0.2, 0.1], 'Scale': [0.3, 0.03, 0], 'Rot': [0.6, 0, 0], 'MatDef': MAT_PLASTIC_BLUE},
        {'Type': SHAPE_TORUS, 'Pos': [0, 0.2, -0.1], 'Scale': [0.3, 0.03, 0], 'Rot': [0.4, 0, 0], 'MatDef': MAT_PLASTIC_GREEN},
    ])

if __name__ == "__main__":
    gen_tables()
    gen_lighting()
    gen_containers()
    gen_kitchen()
    gen_weapons_medieval()
    gen_weapons_scifi()
    gen_nature()
    gen_architecture()
    gen_tools()
    gen_electronics()
    gen_vehicles()
    gen_sports()
    gen_dungeon()
    gen_lab()
    gen_instruments()
    gen_art()
    gen_artifacts()
    gen_space()
    gen_robotics()
    gen_tables()
    gen_lighting()
    gen_containers()
    gen_kitchen()
    gen_weapons_medieval()
    gen_weapons_scifi()
    gen_nature()
    gen_architecture()
    gen_tools()
    gen_electronics()
    gen_vehicles()
    gen_sports()
    gen_dungeon()
    gen_lab()
