# 🤖 Ollama + Blender MCP Integration

Control Blender using natural language through Ollama's Qwen3:30b LLM!

## 🚀 Quick Start

### Prerequisites
- ✓ Blender running with MCP addon
- ✓ Ollama installed with Qwen3:30b
- ✓ Python 3.10+

### Installation

```bash
# 1. Navigate to project
cd /Users/yuneshalee/Blender-4/blender-mcp-main

# 2. Install dependencies
uv sync

# 3. Test Blender connection
python3 test_connection.py

# 4. Start the interactive client
./start_ollama_blender.sh
# or
uv run python ollama_blender_client.py
```

## 💬 Example Usage

```
You: Create a red sphere at position (2, 0, 0)
AI: [Executing: execute_blender_code]
    ✓ Created a red sphere at (2, 0, 0)

You: Add three-point lighting around it
AI: [Executing: execute_blender_code]
    ✓ Set up key, fill, and rim lights

You: Search for wood textures on Polyhaven
AI: [Executing: search_polyhaven_assets]
    Found 15 wood textures...
```

## 📚 Documentation

- **[OLLAMA_INTEGRATION.md](OLLAMA_INTEGRATION.md)** - Complete integration guide
- **[demo_examples.md](demo_examples.md)** - 25+ example prompts to try
- **[CONFIGURATION_GUIDE.md](CONFIGURATION_GUIDE.md)** - Setup and configuration
- **[TESTING_GUIDE.md](TESTING_GUIDE.md)** - Connection testing

## 🎯 What Can You Do?

### Basic Operations
- Get scene information
- Create and modify objects
- Change materials and colors
- Control cameras and lighting

### Asset Management
- Search Polyhaven for HDRIs, textures, models
- Search Sketchfab for 3D models
- Download and import assets automatically

### Advanced Features
- Execute arbitrary Python code in Blender
- Generate 3D models with Hyper3D AI
- Set up complex scenes with natural language
- Animate objects and cameras

## 🛠️ Available Tools

The AI has access to these Blender MCP tools:

| Tool | Description |
|------|-------------|
| `get_scene_info` | Get current scene details |
| `get_object_info` | Get specific object info |
| `execute_blender_code` | Run Python code in Blender |
| `get_viewport_screenshot` | Capture viewport image |
| `search_polyhaven_assets` | Search Polyhaven library |
| `download_polyhaven_asset` | Download Polyhaven assets |
| `search_sketchfab_models` | Search Sketchfab |
| `download_sketchfab_model` | Download Sketchfab models |
| `generate_hyper3d_model_via_text` | AI 3D generation |

## 🎨 Example Prompts

### Beginner
```
- "What objects are in the scene?"
- "Create a blue cube"
- "Make the sphere red"
- "Move the camera to look at the cube"
```

### Intermediate
```
- "Create 5 cubes in a row along the X axis"
- "Add three-point lighting for the main object"
- "Search for brick textures and apply one to the cube"
- "Set up a camera for product photography"
```

### Advanced
```
- "Create a simple room with walls, floor, and furniture"
- "Build a staircase with 10 steps"
- "Set up a studio lighting rig with softboxes"
- "Generate a procedural pattern with 100 random spheres"
```

See [demo_examples.md](demo_examples.md) for 25+ more examples!

## 🔧 Configuration

### Change LLM Model

Edit `ollama_blender_client.py`:
```python
OLLAMA_MODEL = "qwen3:30b"  # Change to any Ollama model
```

Options:
- `qwen3:30b` - Best for technical tasks (recommended)
- `qwen3-coder:30b` - Specialized for coding
- `llama3:latest` - General purpose
- Any model you have in Ollama

### Change Ollama Host

```python
OLLAMA_API_URL = "http://your-host:11434/api/chat"
```

## 📁 Project Structure

```
blender-mcp-main/
├── ollama_blender_client.py    # Main Ollama integration
├── start_ollama_blender.sh     # Quick start script
├── test_connection.py          # Connection test utility
├── src/blender_mcp/
│   └── server.py               # MCP server
├── addon.py                    # Blender addon
├── OLLAMA_INTEGRATION.md       # Detailed guide
├── demo_examples.md            # Example prompts
├── CONFIGURATION_GUIDE.md      # Setup guide
└── TESTING_GUIDE.md            # Testing guide
```

## 🐛 Troubleshooting

### Blender Not Connected
```bash
# Test connection
python3 test_connection.py

# Ensure Blender is running with MCP addon enabled
```

### Ollama Not Running
```bash
# Check Ollama
curl http://localhost:11434/api/tags

# Start Ollama if needed
ollama serve
```

### Model Not Found
```bash
# Pull the model
ollama pull qwen3:30b

# Verify
ollama list
```

See [TESTING_GUIDE.md](TESTING_GUIDE.md) for more troubleshooting.

## 🎓 How It Works

```
┌─────────────────────────────────────────────────┐
│  You: "Create a red sphere"                     │
└────────────────┬────────────────────────────────┘
                 ↓
┌─────────────────────────────────────────────────┐
│  Ollama (Qwen3:30b)                             │
│  - Understands natural language                 │
│  - Decides which tool to use                    │
│  - Generates tool call JSON                     │
└────────────────┬────────────────────────────────┘
                 ↓
┌─────────────────────────────────────────────────┐
│  MCP Client (Python)                            │
│  - Parses tool call                             │
│  - Executes appropriate function                │
└────────────────┬────────────────────────────────┘
                 ↓
┌─────────────────────────────────────────────────┐
│  Blender MCP Server                             │
│  - Receives command via socket                  │
│  - Executes in Blender                          │
│  - Returns result                               │
└────────────────┬────────────────────────────────┘
                 ↓
┌─────────────────────────────────────────────────┐
│  Blender                                        │
│  - Object created                               │
│  - Material applied                             │
└─────────────────────────────────────────────────┘
```

## 🌟 Features

- **Natural Language Control** - No need to remember Blender API
- **Conversational** - Build scenes through dialog
- **Intelligent** - AI understands context and complex requests
- **Asset Integration** - Direct access to Polyhaven and Sketchfab
- **AI Generation** - Create 3D models from text (Hyper3D)
- **Safe** - Review operations before execution
- **Extensible** - Easy to add new tools and capabilities

## 💡 Tips

1. **Be specific** - "Create a blue metallic sphere" vs "make something"
2. **Break complex tasks** - Step-by-step is more reliable
3. **Use 'scene' command** - Quick info without LLM
4. **Use 'reset'** - Clear history when changing topics
5. **Iterate** - Refine results through conversation

## 🤝 Contributing

Want to add features?

1. Add tool to `src/blender_mcp/server.py`
2. Add tool description to `AVAILABLE_TOOLS`
3. Add execution logic to `execute_tool()`
4. Test and document!

## 📄 License

MIT License - See LICENSE file

## 🙏 Credits

- **MCP** - Anthropic's Model Context Protocol
- **Ollama** - Local LLM runtime
- **Qwen3** - Alibaba's language model
- **Blender** - Open source 3D creation suite

## 🚀 Next Steps

1. **Read the guides:**
   - [OLLAMA_INTEGRATION.md](OLLAMA_INTEGRATION.md) for detailed setup
   - [demo_examples.md](demo_examples.md) for example prompts

2. **Start the client:**
   ```bash
   ./start_ollama_blender.sh
   ```

3. **Try some examples:**
   ```
   You: What's in the scene?
   You: Create a red sphere
   You: Search for wood textures
   ```

4. **Experiment and have fun!** 🎉

---

**Need help?** Check the troubleshooting section in [OLLAMA_INTEGRATION.md](OLLAMA_INTEGRATION.md)

**Want more examples?** See [demo_examples.md](demo_examples.md) for 25+ prompts to try!
