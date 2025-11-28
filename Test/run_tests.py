import sys
import os
import numpy as np
import glob

# Add Library to Path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from kalpana3d import render_yaml
from kalpana3d.utils.parser import parse_scene
from kalpana3d.core.engine import render_scene as engine_render
from PIL import Image

def render_multi_view(yaml_path, output_base, width=400, height=300):
    print(f"Loading Scene: {yaml_path}")
    try:
        scene = parse_scene(yaml_path)
    except Exception as e:
        print(f"  Error parsing scene: {e}")
        return

    # Views
    views = [
        ('main', scene['camera']['Pos'], scene['camera']['LookAt'])
    ]
    
    buffer = np.zeros((height * width * 3), dtype=np.float32)
    
    for name, pos, target in views:
        print(f"  Rendering View: {name}")
        
        try:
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
        except Exception as e:
            print(f"  Error rendering view {name}: {e}")

def main():
    scenes_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../scenes'))
    output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../gallery/images'))
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Run Batches 16-20
    patterns = ['cat16*.yaml', 'cat17*.yaml', 'cat18*.yaml', 'cat19*.yaml', 'cat20*.yaml']

    tests = []
    for p in patterns:
        tests.extend(glob.glob(os.path.join(scenes_dir, p)))

    tests.sort()

    for input_path in tests:
        filename = os.path.basename(input_path)
        output_base = os.path.join(output_dir, filename.replace('.yaml', ''))
        
        print(f"Running Test: {filename}")
        render_multi_view(input_path, output_base)

if __name__ == "__main__":
    main()
