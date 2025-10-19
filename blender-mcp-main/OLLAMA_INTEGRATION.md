# Ollama + Blender MCP Integration Guide

Control Blender using natural language through Ollama LLMs (Qwen3:30b)!

## Overview

This integration allows you to:
- Chat with an AI (Qwen3:30b) to control Blender
- Use natural language to create 3D objects
- Search and download assets from Polyhaven and Sketchfab
- Execute Python code in Blender through conversation
- Get scene information and modify objects

## Architecture

```
You (Natural Language)
    ↓
Ollama (Qwen3:30b LLM)
    ↓
MCP Tools (Python Functions)
    ↓
Blender (Via Socket Connection)
```

## Prerequisites

1. **Blender** - Running with MCP addon enabled
2. **Ollama** - Running with Qwen3:30b model
3. **Python packages** - Installed via uv

## Setup

### Step 1: Verify Ollama is Running

```bash
# Check Ollama status
ollama list

# Should show qwen3:30b in the list
# If not, pull the model:
ollama pull qwen3:30b
```

### Step 2: Verify Blender is Connected

```bash
cd /Users/yuneshalee/Blender-4/blender-mcp-main
python3 test_connection.py
```

Should show: `✓ SUCCESS! MCP Server can communicate with Blender!`

### Step 3: Install Dependencies

```bash
cd /Users/yuneshalee/Blender-4/blender-mcp-main
uv sync
```

## Usage

### Starting the Interactive Client

```bash
# Navigate to project directory
cd /Users/yuneshalee/Blender-4/blender-mcp-main

# Run the Ollama-Blender client
uv run python ollama_blender_client.py

# Or if you've synced with the new script entry:
# uv run ollama-blender
```

You'll see:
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

You:
```

## Example Conversations

### Example 1: Getting Scene Information

```
You: What's in the current scene?

AI: [Executing: get_scene_info]

The scene contains 3 objects:
- Camera
- Cube (mesh object at origin)
- Light

The active camera is "Camera" and the scene is using Cycles render engine.
```

### Example 2: Creating Objects

```
You: Create a red sphere at position (2, 0, 0)

AI: [Executing: execute_blender_code]

I've created a red sphere at position (2, 0, 0) for you. The sphere has been
added to the scene with a red material applied.
```

### Example 3: Modifying Objects

```
You: Make the Cube twice as large and blue

AI: [Executing: execute_blender_code]

Done! I've scaled the Cube to twice its original size and changed its color to blue.
```

### Example 4: Searching for Assets

```
You: Find some wood textures on Polyhaven

AI: [Executing: search_polyhaven_assets]

I found several wood textures on Polyhaven:
1. wood_planks_01 - High quality wooden planks
2. wood_floor_02 - Oak floor texture
3. wood_table_001 - Polished table wood
...

Would you like me to download any of these?
```

### Example 5: Downloading Assets

```
You: Yes, download wood_planks_01 in 2k resolution

AI: [Executing: download_polyhaven_asset]

Successfully downloaded and imported wood_planks_01 at 2k resolution.
The material has been created with all texture maps (diffuse, normal, roughness).
```

### Example 6: Complex Scene Building

```
You: Create a simple room with a floor, four walls, and a table in the center

AI: [Executing: execute_blender_code]

I'll create this step by step:
1. First, creating the floor...
2. Now adding the four walls...
3. Finally, adding a table in the center...

Done! I've created a simple room with a floor (10x10m), four walls (3m high),
and a table (1x2m) positioned at the center.
```

## Available Commands

While chatting, you can use these special commands:

- **quit**, **exit**, **q** - Exit the program
- **reset** - Clear conversation history and start fresh
- **scene** - Quick scene info without using the LLM

## Available Blender Tools

The AI has access to these Blender MCP tools:

### Scene Information
- `get_scene_info` - Get details about current scene
- `get_object_info` - Get details about specific object
- `get_viewport_screenshot` - Capture viewport image

### Code Execution
- `execute_blender_code` - Execute Python code in Blender

### Asset Management (Polyhaven)
- `search_polyhaven_assets` - Search HDRIs, textures, models
- `download_polyhaven_asset` - Download and import assets

### Asset Management (Sketchfab)
- `search_sketchfab_models` - Search for 3D models
- `download_sketchfab_model` - Download and import models

### AI Generation (Hyper3D)
- `generate_hyper3d_model_via_text` - Generate 3D models from text

## Tips for Best Results

### 1. Be Specific
❌ "Make something cool"
✓ "Create a blue metallic sphere with a radius of 2 units"

### 2. Break Complex Tasks into Steps
❌ "Build a complete city"
✓ "First create a ground plane, then add a few buildings"

### 3. Use Descriptive Names
✓ "Create a red cube called 'PlayerCharacter'"
✓ "Add a light named 'KeyLight' above the scene"

### 4. Ask for Verification
✓ "Show me what objects are in the scene after adding the sphere"
✓ "Get info about the Cube object to verify the changes"

### 5. Iterate
```
You: Create a cube
AI: [Creates cube]

You: Now make it red
AI: [Colors it red]

You: And rotate it 45 degrees on the Z axis
AI: [Rotates it]
```

## Configuration

### Changing the LLM Model

Edit `ollama_blender_client.py` and change:

```python
OLLAMA_MODEL = "qwen3:30b"  # Change to any Ollama model
```

Available models:
- `qwen3:30b` - Excellent for coding and technical tasks (recommended)
- `qwen3-coder:30b` - Specialized for coding
- `llama3:latest` - Good general purpose model
- Any other Ollama model you have installed

### Changing Ollama API URL

If Ollama is running on a different host:

```python
OLLAMA_API_URL = "http://your-host:11434/api/chat"
```

### Adding Custom Tools

To add your own Blender tools:

1. Add tool to MCP server in `src/blender_mcp/server.py`
2. Add tool description to `AVAILABLE_TOOLS` in `ollama_blender_client.py`
3. Add tool execution logic in `execute_tool()` method

## Troubleshooting

### Issue: "Cannot connect to Blender"

**Solution:**
```bash
# Test Blender connection first
python3 test_connection.py

# Should show SUCCESS
```

### Issue: "Error communicating with Ollama"

**Solution:**
```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# Restart Ollama if needed
ollama serve
```

### Issue: "Model not found"

**Solution:**
```bash
# Pull the model
ollama pull qwen3:30b

# Verify it's available
ollama list
```

### Issue: LLM not calling tools correctly

**Causes:**
- Model hallucinating tool calls
- JSON parsing errors

**Solution:**
- Try a different model (qwen3-coder:30b is very good at structured output)
- Simplify your request
- Check the conversation history with 'reset' command

### Issue: Timeout errors

**Solution:**
- Increase timeout in the `chat_with_ollama()` method
- Use a smaller/faster model for quick iterations
- Break complex requests into smaller steps

## Advanced Usage

### Running Non-Interactively

You can modify the script to run in batch mode:

```python
# In ollama_blender_client.py, add:
def run_batch(commands: list[str]):
    client = OllamaBlenderClient()
    if not client.connect_to_blender():
        return

    for command in commands:
        response = client.chat_with_ollama(command)
        print(f"Command: {command}")
        print(f"Response: {response}\n")

# Then use it:
commands = [
    "Create a red sphere",
    "Create a blue cube at (2, 0, 0)",
    "Add a camera looking at the origin"
]
run_batch(commands)
```

### Logging Conversations

Add conversation logging:

```python
import datetime

# In OllamaBlenderClient class:
def save_conversation(self, filename=None):
    if not filename:
        filename = f"conversation_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    with open(filename, 'w') as f:
        json.dump(self.conversation_history, f, indent=2)

    print(f"Conversation saved to {filename}")
```

### Using with Different Render Engines

```
You: Switch to Eevee render engine and enable bloom

AI: [Executing: execute_blender_code]

Switched to Eevee render engine and enabled bloom effect for you!
```

## Examples: Common Blender Tasks

### Scene Setup
```
You: Set up a basic scene with three-point lighting

AI: [Creates key light, fill light, and rim light with proper positioning]
```

### Modeling
```
You: Create a simple chair using cubes

AI: [Creates seat, backrest, and four legs using scaled cubes]
```

### Materials
```
You: Add a glass material to the sphere

AI: [Creates glass shader with proper transparency and refraction]
```

### Animation
```
You: Animate the cube rotating 360 degrees over 60 frames

AI: [Adds rotation keyframes for animation]
```

### Rendering
```
You: Set up render settings for a high-quality image at 1920x1080

AI: [Configures resolution, samples, and render settings]
```

## Performance Tips

1. **Use Qwen3:30b for complex tasks** - It understands Blender API very well
2. **Use smaller models for simple tasks** - llama3:latest is faster
3. **Keep conversation focused** - Use 'reset' to clear history when changing topics
4. **Test commands incrementally** - Verify each step before proceeding
5. **Use 'scene' command** - For quick status checks without LLM overhead

## Integration with Other Tools

### With Blender Scripts

You can combine this with existing Blender scripts:

```
You: Run my script at /path/to/script.py

AI: [Executes the script through execute_blender_code]
```

### With Asset Libraries

```
You: Search for "medieval sword" on Sketchfab and download the first result

AI: [Searches Sketchfab, gets results, downloads the model]
```

### With AI Generation

```
You: Generate a 3D model of a coffee mug using Hyper3D

AI: [Creates generation task, polls status, imports when ready]
```

## Safety Notes

- The LLM can execute arbitrary Python code in Blender
- Always review what the AI is doing, especially with execute_blender_code
- Save your work before trying experimental commands
- The AI has full access to your Blender scene

## Customization Ideas

1. **Add voice input** - Use speech-to-text library
2. **Add image understanding** - Send screenshots to vision models
3. **Add workflow presets** - Create templates for common tasks
4. **Add undo/redo** - Track operations for rollback
5. **Add multi-step planning** - Let AI break down complex tasks automatically

## Resources

- Blender Python API: https://docs.blender.org/api/current/
- Ollama Documentation: https://github.com/ollama/ollama
- MCP Documentation: https://github.com/anthropics/mcp
- Qwen3 Model: https://ollama.com/library/qwen3

## Support

If you encounter issues:
1. Check Blender connection: `python3 test_connection.py`
2. Check Ollama: `ollama list`
3. Check logs for error messages
4. Try 'reset' to clear conversation state
5. Restart Blender and Ollama if needed

Happy Blending with AI! 🎨🤖
