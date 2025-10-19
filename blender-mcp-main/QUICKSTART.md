# 🚀 Quick Start Guide - Ollama + Blender MCP

Get up and running in 3 minutes!

## ✅ Pre-flight Check

Make sure you have:
- [ ] Blender open and running
- [ ] Ollama installed (`ollama --version`)
- [ ] Qwen3:30b model (`ollama list` should show it)

## 🎯 Three Simple Steps

### Step 1: Test Blender Connection (30 seconds)

```bash
cd /Users/yuneshalee/Blender-4/blender-mcp-main
python3 test_connection.py
```

**Expected:** `✓ SUCCESS! MCP Server can communicate with Blender!`

**If it fails:**
- Open Blender
- Edit → Preferences → Add-ons → Install → Select `addon.py`
- Enable the "Blender MCP Server" addon
- Check it shows "Server Running" in the sidebar (press `N`)

### Step 2: Install Dependencies (1 minute)

```bash
uv sync
```

**Expected:** "Installed 31 packages"

### Step 3: Start Chatting! (immediate)

```bash
./start_ollama_blender.sh
```

or

```bash
uv run python ollama_blender_client.py
```

**You should see:**
```
============================================================
Ollama + Blender MCP Integration
Model: qwen3:30b
============================================================

✓ Connected to Blender

You can now chat with the AI to control Blender!

You: _
```

## 💬 Try These First Commands

### 1. Check Scene
```
You: What's in the scene?
```

### 2. Create Something
```
You: Create a red sphere
```

### 3. Modify It
```
You: Make it twice as large
```

### 4. Add More
```
You: Add a blue cube next to it
```

### 5. Light It Up
```
You: Add a sun light from above
```

## 🎓 What Just Happened?

1. You typed natural language
2. Ollama's Qwen3:30b understood your request
3. It called the appropriate Blender MCP tool
4. Blender executed the command
5. The AI told you what it did!

## 📚 Learn More

- **[README_OLLAMA.md](README_OLLAMA.md)** - Overview and features
- **[OLLAMA_INTEGRATION.md](OLLAMA_INTEGRATION.md)** - Complete guide
- **[demo_examples.md](demo_examples.md)** - 25+ examples to try

## 🆘 Quick Troubleshooting

### "Cannot connect to Blender"
```bash
# 1. Is Blender running?
# 2. Is the addon enabled?
# 3. Run this:
python3 test_connection.py
```

### "Ollama error"
```bash
# 1. Is Ollama running?
curl http://localhost:11434/api/tags

# 2. Start it if needed:
ollama serve
```

### "Model not found"
```bash
# Pull the model:
ollama pull qwen3:30b
```

## 🎮 Special Commands

While in the chat:
- `quit` or `q` - Exit
- `reset` - Clear conversation history
- `scene` - Quick scene info

## 🎯 Pro Tips

1. **Be specific**: "Create a blue metallic sphere at (2,0,0)"
2. **One step at a time**: Works better than complex requests
3. **Use 'scene'**: Quick status check
4. **Use 'reset'**: Start fresh when changing topics

## 🎨 Example Session

```
You: What's in the scene?
AI: The scene contains 3 objects: Camera, Cube, and Light.

You: Delete the Cube
AI: [Executing: execute_blender_code]
     ✓ Deleted the Cube

You: Create a red sphere at the origin
AI: [Executing: execute_blender_code]
     ✓ Created a red sphere at (0, 0, 0)

You: Add a blue cube at position (3, 0, 0)
AI: [Executing: execute_blender_code]
     ✓ Created a blue cube at (3, 0, 0)

You: Set up three-point lighting
AI: [Executing: execute_blender_code]
     ✓ Added key light, fill light, and rim light

You: Perfect! Now search for wood textures on Polyhaven
AI: [Executing: search_polyhaven_assets]
     Found 15 wood textures...
```

## 🎉 You're Ready!

Start experimenting with natural language control of Blender!

Try these next:
- Build a simple scene
- Search for assets
- Create complex objects
- Set up camera angles
- Experiment with materials

**Have fun! 🚀**

---

Need help? Check [OLLAMA_INTEGRATION.md](OLLAMA_INTEGRATION.md) for detailed docs!
