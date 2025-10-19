# 🚀 Test Ollama + Blender Integration NOW!

## ✅ Pre-flight Check Complete!

Your system is ready:
- ✓ Blender connected (3 objects in scene)
- ✓ Ollama running with Qwen3:30b
- ✓ All dependencies installed

## 🎯 Start Testing (Choose One Method)

### Method 1: Quick Start Script (Recommended)

```bash
cd /Users/yuneshalee/Blender-4/blender-mcp-main
./start_ollama_blender.sh
```

### Method 2: Direct Run

```bash
cd /Users/yuneshalee/Blender-4/blender-mcp-main
uv run python ollama_blender_client.py
```

## 💬 What You'll See

```
============================================================
Ollama + Blender MCP Integration
Model: qwen3:30b
============================================================

✓ Connected to Blender

You can now chat with the AI to control Blender!
Type 'quit', 'exit', or 'q' to exit
Type 'reset' to clear conversation history
Type 'scene' for quick scene info

You: _
```

## 🎮 Try These Commands (In Order)

### 1. Check Scene (Easy)
```
You: What's in the scene?
```

**Expected:** AI will tell you about the 3 objects (Camera, Cube, Light)

### 2. Create a Sphere (Easy)
```
You: Create a red sphere at the origin
```

**Expected:** AI executes code, creates a red sphere at (0,0,0) in Blender

### 3. Modify Object (Easy)
```
You: Make the Cube blue
```

**Expected:** AI changes the Cube's material to blue

### 4. Add Another Object (Medium)
```
You: Create a cylinder at position (3, 0, 0) with height 4
```

**Expected:** AI creates a cylinder at the specified position

### 5. Set Up Lighting (Medium)
```
You: Add a sun light from above the scene
```

**Expected:** AI adds a sun light to the scene

### 6. Search Assets (Advanced)
```
You: Search Polyhaven for wood textures
```

**Expected:** AI searches and shows available wood textures

### 7. Get Object Info (Easy)
```
You: Get information about the Cube object
```

**Expected:** AI shows detailed info about the Cube (location, rotation, scale, etc.)

### 8. Complex Task (Advanced)
```
You: Create a simple scene with a ground plane and 3 colored spheres in a row
```

**Expected:** AI breaks this down into steps and creates the scene

## 🎯 What to Watch For

### ✓ Success Indicators:
- You see `[Executing: tool_name]` messages
- Blender viewport updates with new objects
- AI explains what it did
- No error messages

### ✗ If Something Goes Wrong:

**"Cannot connect to Blender"**
- Check Blender is still open
- Run: `python3 test_connection.py`

**"Ollama error"**
- Check Ollama is still running
- Run: `curl http://localhost:11434/api/tags`

**Timeout errors**
- The model might be slow on first use
- Wait a bit longer or try a simpler command

## 🎨 Visual Test in Blender

After running commands, check in Blender:
1. Objects should appear/change in the 3D viewport
2. Materials should update (colors, etc.)
3. New lights/cameras should be visible

## 📝 Example Full Session

```
You: What's in the scene?
AI: The scene contains 3 objects: Camera, Cube, and Light.

You: Delete the Cube
AI: [Executing: execute_blender_code]
     ✓ Deleted the Cube successfully

You: Create three spheres - red, green, and blue - in a row along the X axis
AI: [Executing: execute_blender_code]
     ✓ Created three spheres:
       - Red sphere at (-2, 0, 0)
       - Green sphere at (0, 0, 0)
       - Blue sphere at (2, 0, 0)

You: Add a sun light from above
AI: [Executing: execute_blender_code]
     ✓ Added sun light at (0, 0, 10) pointing downward

You: Perfect! Now move the camera to view all three spheres
AI: [Executing: execute_blender_code]
     ✓ Positioned camera at (0, -8, 3) looking at the origin
```

## 🛑 Special Commands

While in the client:
- `scene` - Quick scene info (no AI)
- `reset` - Clear conversation history
- `quit` or `q` - Exit the program

## 🎯 Quick Troubleshooting

### Client won't start
```bash
# Make sure you're in the right directory
cd /Users/yuneshalee/Blender-4/blender-mcp-main

# Try running directly
uv run python ollama_blender_client.py
```

### "Module not found" error
```bash
# Reinstall dependencies
uv sync
```

### Blender not responding
```bash
# Test connection
python3 test_connection.py

# If it fails, restart Blender addon
# In Blender: Toggle the addon off and on
```

## 🎉 Success Criteria

You've successfully tested the integration when:
1. ✓ Client starts without errors
2. ✓ You can see the prompt: "You: _"
3. ✓ Commands execute and show `[Executing: ...]`
4. ✓ Objects appear/change in Blender
5. ✓ AI provides feedback about what it did

## 📸 Screenshot Your Success!

When it works, you should see:
- **Terminal:** AI responses and tool executions
- **Blender:** Objects being created/modified in real-time

## 🚀 Ready to Start?

Open your terminal and run:

```bash
cd /Users/yuneshalee/Blender-4/blender-mcp-main
./start_ollama_blender.sh
```

Then try the commands listed above!

---

**Need help?** Check [TESTING_GUIDE.md](TESTING_GUIDE.md) or [OLLAMA_INTEGRATION.md](OLLAMA_INTEGRATION.md)

**Have fun controlling Blender with AI! 🎨🤖**
