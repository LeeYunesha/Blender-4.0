# Ollama-Blender Demo Examples

Quick examples you can try once you start the interactive client.

## Getting Started

Start the client:
```bash
./start_ollama_blender.sh
# or
uv run python ollama_blender_client.py
```

## Beginner Examples

### 1. Scene Information
```
You: What objects are in the scene?
You: Show me information about the Cube
You: What's the active camera?
```

### 2. Creating Basic Objects
```
You: Create a sphere at the origin
You: Add a cylinder at position (3, 0, 0) with height 4
You: Make a torus at (-3, 0, 0)
```

### 3. Coloring Objects
```
You: Make the Cube red
You: Color the sphere with a bright blue material
You: Give the cylinder a green metallic material
```

### 4. Transforming Objects
```
You: Move the Cube to position (2, 2, 0)
You: Scale the sphere to be 1.5 times larger
You: Rotate the cylinder 45 degrees around the Z axis
```

## Intermediate Examples

### 5. Creating Multiple Objects
```
You: Create 5 cubes in a row along the X axis, spaced 2 units apart
You: Make a circle of 8 spheres, each 3 units from the center
```

### 6. Material Properties
```
You: Make the Cube transparent with glass-like properties
You: Add a shiny metallic gold material to the sphere
You: Create a glowing emission material for the cylinder
```

### 7. Lighting
```
You: Add a sun light from above the scene
You: Create a point light at (5, 5, 5) with warm color
You: Set up three-point lighting for the Cube
```

### 8. Camera Control
```
You: Move the camera to look at the Cube from above
You: Position the camera at (7, -7, 5) pointing at the origin
You: Set the camera focal length to 50mm
```

## Advanced Examples

### 9. Complex Modeling
```
You: Create a simple table with 4 legs and a flat top
You: Build a staircase with 10 steps
You: Make a simple house with walls, a floor, and a roof
```

### 10. Using Asset Libraries
```
You: Search Polyhaven for wood textures
You: Download the "wood_planks_01" texture in 2k resolution
You: Apply the wood texture to the Cube

You: Find a "medieval sword" model on Sketchfab
You: Download the first downloadable sword model
```

### 11. Scene Composition
```
You: Create a product photography setup with a backdrop, object pedestal, and three-point lighting
You: Set up a simple room with floor, walls, a table, and chair
```

### 12. Animation Setup
```
You: Keyframe the Cube rotating 360 degrees over 120 frames
You: Animate the sphere moving from (0,0,0) to (5,0,0) over 60 frames
You: Make the camera orbit around the origin over 180 frames
```

### 13. Render Settings
```
You: Set render resolution to 1920x1080
You: Switch to Cycles render engine with 128 samples
You: Enable motion blur and depth of field
```

### 14. Procedural Modeling
```
You: Create a grid of cubes, 10x10, with random heights
You: Generate a spiral of spheres going upward
You: Make a wave pattern with cubes along the X axis
```

### 15. Physics Setup
```
You: Add a plane as a passive rigid body for the ground
You: Make the sphere an active rigid body so it falls
You: Set the Cube as a collision object
```

## Expert Examples

### 16. Shader Nodes
```
You: Create a complex shader for the Cube mixing glossy and diffuse with a Fresnel effect
You: Set up a subsurface scattering material for the sphere to look like wax
```

### 17. Modifiers
```
You: Add a subdivision surface modifier to the Cube with 2 levels
You: Apply an array modifier to create 10 instances along the X axis
You: Add a mirror modifier to the mesh on the X axis
```

### 18. Particle Systems
```
You: Add a particle system to the plane emitting 1000 particles
You: Make the particles look like spheres
You: Set particle lifetime to 100 frames
```

### 19. Scene Organization
```
You: Create a collection called "Lights" and move all lights into it
You: Organize objects into collections by type (meshes, lights, cameras)
You: Hide all objects except the Cube and Camera
```

### 20. Batch Operations
```
You: Select all mesh objects and scale them by 0.5
You: Apply smooth shading to all objects
You: Set all objects to display as wireframe
```

## Creative Examples

### 21. Artistic Scenes
```
You: Create an abstract composition with 20 random colored spheres
You: Build a low-poly tree using cones and cylinders
You: Make a simple robot character using cubes and spheres
```

### 22. Architectural Elements
```
You: Create a door frame with two vertical posts and a horizontal top
You: Build a window with a frame and glass pane
You: Make a simple archway
```

### 23. Product Visualization
```
You: Set up a product shot with a white backdrop, soft lighting, and the Cube as the product
You: Add a reflection plane under the object for a mirror effect
```

### 24. Nature Elements
```
You: Create a simple tree trunk with a cone on top for leaves
You: Make a ground plane with a grass-like material
You: Add clouds using scaled spheres with volume materials
```

## Debugging & Information

### 25. Checking Status
```
You: List all objects in the scene with their locations
You: What modifiers are applied to the Cube?
You: Show me the current render settings
You: What's the total polygon count in the scene?
```

### 26. Cleaning Up
```
You: Delete all objects except the camera and lights
You: Remove all materials from all objects
You: Reset the Cube to default position and rotation
```

## Tips for Effective Prompts

### ✓ Good Prompts
- "Create a red metallic sphere at position (2, 0, 0)"
- "Add three point lights around the Cube for studio lighting"
- "Search for 'brick wall' textures on Polyhaven"

### ✗ Less Effective Prompts
- "Do something cool" (too vague)
- "Make it better" (unclear what to improve)
- "Fix the scene" (no specific issue mentioned)

## Combining Multiple Operations

You can ask for complex operations:

```
You: Create a scene with a ground plane, add a red cube on it,
     position a camera to view it from an angle, add a sun light,
     and set the render resolution to 1920x1080
```

The AI will break this down into steps and execute them sequentially.

## Iterative Refinement

Work iteratively:

```
You: Create a cube
AI: [Creates cube]

You: Make it blue
AI: [Colors it blue]

You: Actually, make it more of a dark navy blue
AI: [Adjusts color]

You: Perfect! Now add a soft white emission to make it glow slightly
AI: [Adds emission]
```

## Error Recovery

If something goes wrong:

```
You: Undo the last operation
You: Delete the sphere I just created
You: Reset the Cube to its original state
```

## Using Scene Command

For quick checks without AI:

```
scene
```

This instantly shows scene info without going through the LLM.

## Experiment!

The AI can understand creative and experimental requests:

```
You: Create something that looks like a futuristic space station
You: Make an abstract art piece with random shapes and colors
You: Build a simple maze using walls
You: Create a spiral galaxy effect using particles
```

Have fun exploring the possibilities! 🚀
