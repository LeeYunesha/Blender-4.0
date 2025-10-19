#!/usr/bin/env python3
"""
Check the actual colors of objects in Blender scene.
Use this to verify what colors the AI actually created.
"""

from blender_mcp.server import get_blender_connection
import json

def check_colors():
    """Check all object colors in the scene"""
    print("Checking object colors in Blender...")
    print("=" * 60)

    blender = get_blender_connection()

    code = """
import bpy
import json

results = []

for obj in bpy.data.objects:
    if obj.type == 'MESH':
        obj_info = {
            'name': obj.name,
            'type': obj.type,
            'location': list(obj.location),
            'materials': []
        }

        if obj.data.materials:
            for mat in obj.data.materials:
                mat_info = {'name': mat.name}

                if mat.use_nodes:
                    bsdf = mat.node_tree.nodes.get('Principled BSDF')
                    if bsdf:
                        color = bsdf.inputs['Base Color'].default_value
                        mat_info['base_color_rgb'] = [
                            round(color[0], 3),
                            round(color[1], 3),
                            round(color[2], 3)
                        ]
                        mat_info['base_color_rgba'] = [
                            round(color[0], 3),
                            round(color[1], 3),
                            round(color[2], 3),
                            round(color[3], 3)
                        ]

                        # Describe the color
                        r, g, b = color[0], color[1], color[2]

                        if r > 0.9 and g < 0.3 and b < 0.3:
                            mat_info['description'] = 'Red'
                        elif r > 0.9 and g > 0.5 and b > 0.5:
                            mat_info['description'] = 'Pink/Light Red'
                        elif r > 0.9 and g < 0.5 and b > 0.5:
                            mat_info['description'] = 'Pink/Magenta'
                        elif r < 0.3 and g > 0.9 and b < 0.3:
                            mat_info['description'] = 'Green'
                        elif r < 0.3 and g < 0.3 and b > 0.9:
                            mat_info['description'] = 'Blue'
                        elif r > 0.9 and g > 0.9 and b < 0.3:
                            mat_info['description'] = 'Yellow'
                        elif r < 0.3 and g > 0.9 and b > 0.9:
                            mat_info['description'] = 'Cyan'
                        elif r > 0.9 and g < 0.3 and b > 0.9:
                            mat_info['description'] = 'Magenta'
                        elif r > 0.7 and g > 0.7 and b > 0.7:
                            mat_info['description'] = 'White/Light Gray'
                        elif r < 0.3 and g < 0.3 and b < 0.3:
                            mat_info['description'] = 'Black/Dark Gray'
                        else:
                            mat_info['description'] = 'Mixed/Custom Color'

                obj_info['materials'].append(mat_info)

        results.append(obj_info)

print(json.dumps(results, indent=2))
"""

    result = blender.send_command('execute_code', {'code': code})

    if 'result' in result:
        # Parse the JSON output
        try:
            objects = json.loads(result['result'])

            print(f"\nFound {len(objects)} mesh objects:\n")

            for obj in objects:
                print(f"Object: {obj['name']}")
                print(f"  Location: ({obj['location'][0]:.2f}, {obj['location'][1]:.2f}, {obj['location'][2]:.2f})")

                if obj['materials']:
                    for mat in obj['materials']:
                        print(f"  Material: {mat['name']}")
                        if 'base_color_rgb' in mat:
                            rgb = mat['base_color_rgb']
                            print(f"    RGB: ({rgb[0]}, {rgb[1]}, {rgb[2]})")
                            print(f"    Description: {mat['description']}")
                else:
                    print(f"  No materials")

                print()

        except json.JSONDecodeError:
            print("Raw result:", result['result'])
    else:
        print("Error:", result)

    print("=" * 60)

if __name__ == "__main__":
    check_colors()
