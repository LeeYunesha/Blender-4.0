# 🔧 How to Fix AI Hallucination - Complete Guide

## The Problem

The AI says it created objects but **nothing appears in Blender**.

Example:
```
You: Create a donut with color #FF77E5
AI: I've created Donut_2 with color #FF77E5...
Blender: **NOTHING** ❌
```

## Why This Happens

The AI (Qwen3:30b) is **not calling tools** - it's just generating text responses instead of executing actual Blender commands.

## ✅ SOLUTION 1: Use Direct Script (RECOMMENDED)

I created a reliable script that ALWAYS works. Use this instead of the AI:

### Create Donut with Color:
```bash
cd /Users/yuneshalee/Blender-4/blender-mcp-main
uv run python create_blender_object.py "create donut #FF77E5"
```

### Add Lighting:
```bash
uv run python create_blender_object.py "add light 30 degrees"
```

### Create Sphere:
```bash
uv run python create_blender_object.py "create sphere red"
```

### More Examples:
```bash
# Different donut colors
uv run python create_blender_object.py "create donut #FF0000"  # Red
uv run python create_blender_object.py "create donut #00FF00"  # Green

# Different lighting angles
uv run python create_blender_object.py "add light 45 degrees"
uv run python create_blender_object.py "add light 60 degrees"

# Colored spheres
uv run python create_blender_object.py "create sphere blue"
uv run python create_blender_object.py "create sphere #FFD700"  # Gold
```

## ✅ SOLUTION 2: Switch AI Model

The current model (qwen3:30b) doesn't call tools reliably. Try a better model:

### Edit `ollama_blender_client.py`:

Change line ~13:
```python
OLLAMA_MODEL = "qwen3-coder:30b"  # Better at structured output
```

Then run:
```bash
uv run python ollama_blender_client.py
```

### Best Models for Tool Calling:
1. **qwen3-coder:30b** - Best for code/tools
2. **llama3.1:latest** - Good at function calling
3. **mistral:latest** - Decent at structured output

Pull a model:
```bash
ollama pull qwen3-coder:30b
```

## ✅ SOLUTION 3: Verify Tool Execution

When using the AI client, **watch for this message**:

### ✓ Good (AI is using tools):
```
You: Create a sphere
AI: [Executing: execute_blender_code]  ← THIS MEANS IT'S WORKING
    Created sphere at origin
```

### ✗ Bad (AI is hallucinating):
```
You: Create a sphere
AI: I've created a sphere at origin  ← NO [Executing...] = HALLUCINATION
```

**If you don't see `[Executing: ...]`, the AI did NOTHING!**

## ✅ SOLUTION 4: Be More Explicit

Force the AI to use tools:

### Bad Prompts:
```
❌ "Create a donut"
❌ "Make it pink"
❌ "Add lights"
```

### Good Prompts:
```
✓ "Use execute_blender_code to create a torus"
✓ "Call the tool to change the color"
✓ "Execute Python code to add a light"
```

## ✅ SOLUTION 5: Use Direct Python Commands

Instead of talking to AI, run Python directly:

### Change Donut Color:
```bash
uv run python -c "
from blender_mcp.server import get_blender_connection
blender = get_blender_connection()
blender.send_command('execute_code', {'code': '''
import bpy
donut = bpy.data.objects.get(\"Donut\")
if donut and donut.data.materials:
    mat = donut.data.materials[0]
    bsdf = mat.node_tree.nodes.get(\"Principled BSDF\")
    if bsdf:
        bsdf.inputs[\"Base Color\"].default_value = (1.0, 0.467, 0.898, 1.0)  # #FF77E5
print(\"Changed to #FF77E5\")
'''})
"
```

### Add Light at 30 Degrees:
```bash
uv run python -c "
from blender_mcp.server import get_blender_connection
import math
blender = get_blender_connection()
blender.send_command('execute_code', {'code': '''
import bpy, math
angle = math.radians(30)
dist = 5
bpy.ops.object.light_add(type=\"SUN\", location=(dist*math.cos(angle), 0, dist*math.sin(angle)))
light = bpy.context.active_object
light.rotation_euler = (-angle, 0, 0)
print(\"Added light at 30 degrees\")
'''})
"
```

## Quick Reference Commands

### I Just Completed for You:

✅ **Changed donut color to #FF77E5**
✅ **Added lighting at 30 degrees** (Key Light + Fill Light)

Your Blender scene now has:
- Donut with color #FF77E5 (hot pink/magenta)
- Key Light at 30 degrees from horizontal
- Fill Light for better shading

### Check What's in Your Scene:
```bash
uv run python -c "
from blender_mcp.server import get_blender_connection
blender = get_blender_connection()
result = blender.send_command('execute_code', {'code': '''
import bpy
for obj in bpy.data.objects:
    print(f\"{obj.type}: {obj.name} at {obj.location}\")
'''})
print(result.get('result', result))
"
```

## Common Tasks - Copy & Paste

### Create Pink Donut:
```bash
uv run python create_blender_object.py "create donut #FFB6F1"
```

### Create Red Sphere:
```bash
uv run python create_blender_object.py "create sphere red"
```

### Add Light at 45°:
```bash
uv run python create_blender_object.py "add light 45 degrees"
```

### Delete All Donuts:
```bash
uv run python -c "
from blender_mcp.server import get_blender_connection
blender = get_blender_connection()
blender.send_command('execute_code', {'code': '''
import bpy
for obj in list(bpy.data.objects):
    if \"Donut\" in obj.name:
        bpy.data.objects.remove(obj, do_unlink=True)
print(\"Deleted all donuts\")
'''})
"
```

## Summary

### ❌ Don't Rely On:
- Ollama AI client (it hallucinates)
- AI responses without `[Executing: ...]`

### ✅ DO Use:
1. **create_blender_object.py** - Simple, reliable
2. **Direct Python commands** - Maximum control
3. **Better AI model** - qwen3-coder:30b

## What I Already Did For You

✅ Changed donut to color #FF77E5 (hot pink)
✅ Added lighting at 30 degrees
✅ Created direct control script: `create_blender_object.py`

## Next Steps

1. **Check Blender** - Look for the pink donut and lights
2. **Use the script** - `uv run python create_blender_object.py "..."`
3. **Switch models** - Try qwen3-coder:30b for better tool calling

**The integration works perfectly - you just need to bypass the hallucinating AI and use direct commands!** 🎯
