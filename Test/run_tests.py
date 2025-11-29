import sys
import os
import numpy as np

# Add Library to Path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from kalpana3d import render_yaml
from kalpana3d.utils.parser import parse_scene
from kalpana3d.core.engine import render_scene as engine_render
from PIL import Image

def render_multi_view(yaml_path, output_base, width=400, height=300):
    print(f"Loading Scene: {yaml_path}")
    scene = parse_scene(yaml_path)
    
    # Views
    views = [
        ('main', scene['camera']['Pos'], scene['camera']['LookAt']),
        ('front', [0, 2, 8], [0, 0, 0]),
        ('back', [0, 2, -8], [0, 0, 0]),
        ('left', [-8, 2, 0], [0, 0, 0]),
        ('right', [8, 2, 0], [0, 0, 0])
    ]
    
    buffer = np.zeros((height * width * 3), dtype=np.float32)
    
    for name, pos, target in views:
        print(f"  Rendering View: {name}")
        
        engine_render(
            width, height, 
            np.array(pos, dtype=np.float32),
            np.array(target, dtype=np.float32),
            float(scene['camera']['FOV']),
            scene['num_objects'],
            scene['object_types'],
            scene['inv_matrices'],
            scene['scales'],
            scene['material_ids'],
            scene['operations'],
            scene['materials'],
            scene['lights'],
            buffer
        )
        
        img_data = (buffer.reshape((height, width, 3)) * 255).astype(np.uint8)
        out_file = f"{output_base}_{name}.png"
        Image.fromarray(img_data).save(out_file)

def main():
    scenes_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../scenes'))
    output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../gallery/images'))
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    tests = [
        #'01_basic_primitives.yaml',
        #'02_transform_stress.yaml',
        #'03_material_study.yaml',
        #'04_boolean_logic.yaml',
        #'05_hierarchical_chain.yaml',
        #'06_organic_blending.yaml',
        #'07_infinite_grid.yaml',
        #'08_complex_structure.yaml',
        '09_modern_chair.yaml',
        '10_round_table.yaml',
        '11_bookshelf.yaml',
        '12_floor_lamp.yaml',
        '13_sofa.yaml',
        #'14_coffee_mug.yaml',
        #'15_dinner_plate.yaml',
        #'16_wine_bottle.yaml',
        #'17_chefs_knife.yaml',
        #'18_frying_pan.yaml',
        #'19_dumbbell.yaml',
        #'20_baseball_bat.yaml',
        #'21_bowling_ball.yaml',
        #'22_yoga_mat.yaml',
        #'23_trophy_cup.yaml',
        #'24_robot_head.yaml',
        #'25_futuristic_crate.yaml',
        #'26_ray_gun.yaml',
        #'27_floating_drone.yaml',
        #'28_teleport_pad.yaml',
        #'29_stylized_tree.yaml',
        #'30_mushroom_cluster.yaml',
        #'31_crystal_gemstone.yaml',
        #'32_rock_formation.yaml',
        #'33_flower.yaml',
        #'34_old_tv.yaml',
        #'35_speaker.yaml',
        #'36_laptop.yaml',
        #'37_smartphone.yaml',
        #'38_camera.yaml',
        #'39_toy_train.yaml',
        #'40_building_block_castle.yaml',
        #'41_spinning_top.yaml',
        #'42_robot_toy.yaml',
        #'43_ball.yaml',
        #'44_greek_column.yaml',
        #'45_archway.yaml',
        #'46_spiral_staircase.yaml',
        #'47_bridge_segment.yaml',
        #'48_fence.yaml',
        #'49_hammer.yaml',
        #'50_wrench.yaml',
        #'51_screwdriver.yaml',
        #'52_gear_cog.yaml',
        #'53_anvil.yaml',
        #'54_mobius_strip.yaml',
        #'55_fractal_cluster.yaml',
        #'56_impossible_triangle.yaml',
        #'57_fluid_splash.yaml',
        #'58_abstract_knot.yaml'
    ]
    
    for test in tests:
        input_path = os.path.join(scenes_dir, test)
        output_base = os.path.join(output_dir, test.replace('.yaml', ''))
        
        if os.path.exists(input_path):
            print(f"Running Test Suite: {test}")
            try:
                render_multi_view(input_path, output_base)
            except Exception as e:
                print(f"FAILED: {test} - {e}")
                import traceback
                traceback.print_exc()
        else:
            print(f"MISSING: {input_path}")

if __name__ == "__main__":
    main()
