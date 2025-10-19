# Troubleshooting AI Color and Description Mismatches

## Issue: AI Says "Pink" But Blender Shows "Red"

This is a common issue when the AI interprets color values differently than how they appear in Blender's viewport.

### Why This Happens:

1. **RGB Value Interpretation**
   - AI might say "pink" for RGB like (1.0, 0.5, 0.5)
   - But this appears as "light red" or "salmon" in Blender
   - Different color perception between AI and human

2. **Lighting Affects Perception**
   - Viewport lighting changes how colors appear
   - AI describes the material color, not the rendered appearance
   - EEVEE vs Cycles shows different results

3. **Material Properties**
   - Metallic/Roughness affects color appearance
   - Specular highlights make colors look different
   - AI describes base color, not final rendered result

### Solutions:

#### Solution 1: Verify Colors After Creation

Add a verification step in your prompts:

```
You: Create a pink torus and tell me the exact RGB values you used

AI: [Creates torus with RGB (1.0, 0.5, 0.5)]
    Created pink torus at origin with color RGB(1.0, 0.5, 0.5)
```

Then you can see exactly what color values were used.

#### Solution 2: Be More Specific About Colors

Instead of:
```
❌ You: Create a pink sphere
```

Try:
```
✓ You: Create a sphere with RGB color (1.0, 0.75, 0.8) for a light pink
✓ You: Create a bright pink sphere with RGB (1.0, 0.0, 0.5)
✓ You: Create a hot pink sphere with RGB (1.0, 0.4, 0.7)
```

#### Solution 3: Ask AI to Check What It Created

After creation:
```
You: What color is the torus you just created? Show me the RGB values.
```

The AI can query Blender and tell you the actual values.

#### Solution 4: Adjust Colors Iteratively

```
You: Create a pink torus
AI: [Creates torus]

You: That looks too red. Make it lighter pink
AI: [Adjusts color]

You: Perfect! Now it's the right pink
```

### Understanding Color Values:

| AI Description | RGB Values | What You See |
|----------------|------------|--------------|
| "Pink" | (1.0, 0.5, 0.5) | Light red / Salmon |
| "Hot Pink" | (1.0, 0.4, 0.7) | Vibrant pink |
| "Light Pink" | (1.0, 0.8, 0.9) | Pastel pink |
| "Magenta" | (1.0, 0.0, 1.0) | Bright purple-pink |
| "Red" | (1.0, 0.0, 0.0) | Pure red |

### Quick Fix Script

If the AI creates the wrong color, you can fix it manually:

```python
# In Blender's Python console or through the AI:
import bpy
obj = bpy.data.objects['Torus']
mat = obj.data.materials[0]
if mat.use_nodes:
    bsdf = mat.node_tree.nodes.get('Principled BSDF')
    if bsdf:
        # Set to true hot pink
        bsdf.inputs[0].default_value = (1.0, 0.4, 0.7, 1.0)
```

Or just ask the AI:
```
You: Change the torus color to RGB (1.0, 0.4, 0.7)
```

### Improved Prompting Examples:

**Bad (Vague):**
```
Create a pink torus
Create a greenish cube
Make it bluish
```

**Good (Specific):**
```
Create a torus with hot pink color RGB(1.0, 0.4, 0.7)
Create a cube with forest green color RGB(0.13, 0.55, 0.13)
Make it navy blue with RGB(0.0, 0.0, 0.5)
```

### Checking Colors in Blender:

1. **Select the object** (Torus)
2. **Go to Material Properties** (sphere icon on the right)
3. **Look at Base Color** in the Principled BSDF
4. **Compare the RGB values** with what the AI said

### Color Communication Tips:

1. **Use RGB values** when precision matters
2. **Use color names** for quick iterations
3. **Ask for verification** after creation
4. **Adjust iteratively** if needed
5. **Take screenshots** to show the AI (future feature)

### For Other Attribute Mismatches:

The same issue can happen with:
- **Size**: AI says "small" but looks "medium" to you
- **Position**: AI says "above" but it's "to the side"
- **Rotation**: AI says "45 degrees" but looks different
- **Scale**: AI says "2x" but looks bigger/smaller

**Solution**: Always be specific with numbers when possible!

```
✓ Position: "at coordinates (2, 3, 1)"
✓ Rotation: "rotate 45 degrees on the Z axis"
✓ Scale: "scale to 1.5 on all axes"
✓ Size: "radius of 2 units"
```

### Testing Color Accuracy:

Create a test script to verify colors:

```python
# Save as test_colors.py
from blender_mcp.server import get_blender_connection

blender = get_blender_connection()

# Get all objects and their colors
result = blender.send_command('execute_code', {'code': '''
import bpy
for obj in bpy.data.objects:
    if obj.type == 'MESH' and obj.data.materials:
        mat = obj.data.materials[0]
        if mat.use_nodes:
            bsdf = mat.node_tree.nodes.get('Principled BSDF')
            if bsdf:
                color = bsdf.inputs[0].default_value
                print(f"{obj.name}: RGB({color[0]:.3f}, {color[1]:.3f}, {color[2]:.3f})")
'''})

print(result)
```

Run it:
```bash
uv run python test_colors.py
```

### Summary:

The AI is working correctly - it's just a difference in color perception and naming conventions. The object IS being created with the color the AI intended, but human perception and naming might differ.

**Best Practice:**
- Use specific RGB values for precise colors
- Accept some variation in color names
- Verify and adjust iteratively
- Focus on the result, not the description

The important thing is: **The AI successfully controlled Blender and created the object!** 🎉

If the color isn't exactly what you want, just ask the AI to adjust it!
