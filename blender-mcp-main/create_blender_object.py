#!/usr/bin/env python3
"""
Direct Blender Control Script
Use this instead of the AI when you need reliable results.

Usage:
    python create_blender_object.py "command description"

Examples:
    python create_blender_object.py "create donut #FF77E5"
    python create_blender_object.py "add light 30 degrees"
    python create_blender_object.py "create sphere red"
"""

import sys
from blender_mcp.server import get_blender_connection
import re

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple (0-1 range)"""
    hex_color = hex_color.lstrip('#')
    r = int(hex_color[0:2], 16) / 255.0
    g = int(hex_color[2:4], 16) / 255.0
    b = int(hex_color[4:6], 16) / 255.0
    return (r, g, b, 1.0)

def create_donut(color_hex="#FFB6F1", location=(0, 0, 0)):
    """Create a donut with specified color"""
    blender = get_blender_connection()

    r, g, b, a = hex_to_rgb(color_hex)

    code = f'''
import bpy

# Remove old donuts
for obj in list(bpy.data.objects):
    if "Donut" in obj.name:
        bpy.data.objects.remove(obj, do_unlink=True)

# Create torus
bpy.ops.mesh.primitive_torus_add(
    location=({location[0]}, {location[1]}, {location[2]}),
    major_radius=2.0,
    minor_radius=1.0
)

donut = bpy.context.active_object
donut.name = "Donut"

# Create material
mat = bpy.data.materials.new(name="DonutMaterial")
mat.use_nodes = True
bsdf = mat.node_tree.nodes.get("Principled BSDF")
if bsdf:
    bsdf.inputs["Base Color"].default_value = ({r}, {g}, {b}, {a})

donut.data.materials.clear()
donut.data.materials.append(mat)
bpy.ops.object.shade_smooth()

print(f"Created Donut at {location} with color {color_hex}")
'''

    result = blender.send_command('execute_code', {'code': code})
    return result

def add_light(angle_degrees=30, light_type="SUN"):
    """Add a light at specified angle"""
    blender = get_blender_connection()

    code = f'''
import bpy
import math

angle_rad = math.radians({angle_degrees})
distance = 5

x = distance * math.cos(angle_rad)
z = distance * math.sin(angle_rad)

bpy.ops.object.light_add(type="{light_type}", location=(x, 0, z))
light = bpy.context.active_object
light.name = "Light_{angle_degrees}deg"
light.data.energy = 3.0
light.rotation_euler = (-angle_rad, 0, 0)

print(f"Added {light_type} light at {angle_degrees} degrees")
'''

    result = blender.send_command('execute_code', {'code': code})
    return result

def create_sphere(color="red", location=(0, 0, 0)):
    """Create a sphere"""
    blender = get_blender_connection()

    color_map = {
        "red": (1.0, 0.0, 0.0, 1.0),
        "green": (0.0, 1.0, 0.0, 1.0),
        "blue": (0.0, 0.0, 1.0, 1.0),
        "yellow": (1.0, 1.0, 0.0, 1.0),
        "pink": (1.0, 0.4, 0.7, 1.0),
        "white": (1.0, 1.0, 1.0, 1.0),
    }

    if color.startswith('#'):
        r, g, b, a = hex_to_rgb(color)
    else:
        r, g, b, a = color_map.get(color.lower(), (0.8, 0.8, 0.8, 1.0))

    code = f'''
import bpy

bpy.ops.mesh.primitive_uv_sphere_add(location=({location[0]}, {location[1]}, {location[2]}))
sphere = bpy.context.active_object

mat = bpy.data.materials.new(name="SphereMaterial")
mat.use_nodes = True
bsdf = mat.node_tree.nodes.get("Principled BSDF")
if bsdf:
    bsdf.inputs["Base Color"].default_value = ({r}, {g}, {b}, {a})

sphere.data.materials.append(mat)
bpy.ops.object.shade_smooth()

print(f"Created sphere at {location} with color {color}")
'''

    result = blender.send_command('execute_code', {'code': code})
    return result

def parse_command(command_str):
    """Parse natural language command"""
    command_lower = command_str.lower()

    # Extract hex color if present
    hex_match = re.search(r'#([0-9A-Fa-f]{6})', command_str)
    color = hex_match.group(0) if hex_match else None

    # Extract angle if present
    angle_match = re.search(r'(\d+)\s*deg', command_lower)
    angle = int(angle_match.group(1)) if angle_match else 30

    if 'donut' in command_lower or 'torus' in command_lower:
        if color:
            print(f"Creating donut with color {color}...")
            return create_donut(color_hex=color)
        else:
            print("Creating donut with default color...")
            return create_donut()

    elif 'light' in command_lower:
        print(f"Adding light at {angle} degrees...")
        return add_light(angle_degrees=angle)

    elif 'sphere' in command_lower:
        if color:
            print(f"Creating sphere with color {color}...")
            return create_sphere(color=color)
        else:
            color_word = None
            for c in ['red', 'green', 'blue', 'yellow', 'pink', 'white']:
                if c in command_lower:
                    color_word = c
                    break
            print(f"Creating sphere with color {color_word or 'gray'}...")
            return create_sphere(color=color_word or "gray")

    else:
        print("Command not recognized. Try:")
        print("  - create donut #FF77E5")
        print("  - add light 30 degrees")
        print("  - create sphere red")
        return None

def main():
    if len(sys.argv) < 2:
        print("Direct Blender Control Script")
        print("=" * 60)
        print("\nUsage:")
        print("  python create_blender_object.py 'command'")
        print("\nExamples:")
        print("  python create_blender_object.py 'create donut #FF77E5'")
        print("  python create_blender_object.py 'add light 30 degrees'")
        print("  python create_blender_object.py 'create sphere red'")
        print("  python create_blender_object.py 'change donut color #FF0000'")
        print("\nQuick Commands:")
        print("  donut <color>     - Create a donut")
        print("  light <angle>     - Add light at angle")
        print("  sphere <color>    - Create a sphere")
        return

    command = ' '.join(sys.argv[1:])
    print("=" * 60)
    print(f"Command: {command}")
    print("=" * 60)

    result = parse_command(command)

    if result:
        print("\n✓ SUCCESS!")
        if 'result' in result:
            print(result['result'])
    print("=" * 60)

if __name__ == "__main__":
    main()
