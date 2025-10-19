# 📁 Project Files Overview

Complete guide to all files in the Ollama + Blender MCP integration.

## 🚀 Getting Started Files

### **QUICKSTART.md** (3.7K) - START HERE!
Quick 3-minute setup guide to get running immediately.
```bash
cat QUICKSTART.md
```

### **README_OLLAMA.md** (8.6K) - Main Documentation
Complete overview of the Ollama integration with examples and features.

## 📚 Detailed Guides

### **OLLAMA_INTEGRATION.md** (11K) - Complete Integration Guide
- Setup instructions
- Usage examples  
- Configuration options
- Troubleshooting
- Advanced features

### **CONFIGURATION_GUIDE.md** (8.5K) - Configuration & Setup
- Installation with uv and pip
- Project structure
- Dependencies
- Environment setup
- Step-by-step algorithm

### **TESTING_GUIDE.md** (10K) - Connection Testing
- 5 different testing methods
- Troubleshooting checklist
- Common issues and solutions
- Health monitoring

### **demo_examples.md** (6.8K) - 25+ Example Prompts
- Beginner examples
- Intermediate examples  
- Advanced examples
- Tips and tricks

## 🔧 Executable Scripts

### **ollama_blender_client.py** (12K) - Main Integration Script
The core Python script that connects Ollama to Blender MCP.

**Run it:**
```bash
uv run python ollama_blender_client.py
```

**Features:**
- Conversational AI interface
- Tool execution
- Natural language processing
- Blender command execution

### **test_connection.py** (4.4K) - Connection Test Utility
Tests if Blender is connected and responsive.

**Run it:**
```bash
python3 test_connection.py
```

**Output:**
- ✓ Connection status
- ✓ Scene information
- ✓ Response validation

### **start_ollama_blender.sh** (1.6K) - Quick Start Script
Automated startup script with checks.

**Run it:**
```bash
./start_ollama_blender.sh
```

**Checks:**
- Blender connection
- Ollama status
- Model availability
- Auto-starts client

## 🔌 MCP Server Files

### **src/blender_mcp/server.py** (Large) - MCP Server
The MCP server that provides tools for Blender control.

**Tools provided:**
- get_scene_info
- get_object_info
- execute_blender_code
- get_viewport_screenshot
- search_polyhaven_assets
- download_polyhaven_asset
- search_sketchfab_models
- download_sketchfab_model
- generate_hyper3d_model_via_text

### **addon.py** (77K) - Blender Addon
Install this in Blender to enable MCP server.

**Installation:**
1. Blender → Edit → Preferences → Add-ons
2. Click "Install"
3. Select addon.py
4. Enable "Blender MCP Server"

## ⚙️ Configuration Files

### **pyproject.toml** - Project Configuration
Defines:
- Project metadata
- Dependencies (mcp[cli], requests)
- Entry points (blender-mcp, ollama-blender)
- Build system

### **uv.lock** - Locked Dependencies
Locked versions for reproducible builds (used by uv).

## 📖 Documentation Files

### **README.md** (8.9K) - Original Project README
Original documentation for the base Blender MCP project.

### **LICENSE** - MIT License
Project licensing information.

## 🗂️ Directory Structure

```
blender-mcp-main/
│
├── 🚀 QUICKSTART FILES
│   ├── QUICKSTART.md                  # Start here!
│   ├── README_OLLAMA.md               # Main docs
│   └── start_ollama_blender.sh        # Quick start script
│
├── 📚 DETAILED GUIDES
│   ├── OLLAMA_INTEGRATION.md          # Complete guide
│   ├── CONFIGURATION_GUIDE.md         # Setup guide
│   ├── TESTING_GUIDE.md               # Testing guide
│   └── demo_examples.md               # Example prompts
│
├── 🔧 EXECUTABLE SCRIPTS
│   ├── ollama_blender_client.py       # Main integration
│   ├── test_connection.py             # Connection test
│   └── main.py                        # Original entry point
│
├── 🔌 BLENDER INTEGRATION
│   ├── addon.py                       # Blender addon
│   └── src/blender_mcp/
│       ├── __init__.py                # Package init
│       └── server.py                  # MCP server
│
├── ⚙️ CONFIGURATION
│   ├── pyproject.toml                 # Project config
│   └── uv.lock                        # Dependency lock
│
└── 📖 DOCUMENTATION
    ├── README.md                      # Original README
    ├── LICENSE                        # MIT License
    └── FILES_OVERVIEW.md              # This file!
```

## 🎯 Quick Reference - Which File to Use?

### "I want to get started quickly"
→ **QUICKSTART.md**

### "I want to understand the full system"
→ **README_OLLAMA.md**

### "I want to run the integration"
→ **./start_ollama_blender.sh**

### "I need to test if Blender is connected"
→ **python3 test_connection.py**

### "I want example prompts to try"
→ **demo_examples.md**

### "I'm having connection issues"
→ **TESTING_GUIDE.md**

### "I need to configure the system"
→ **CONFIGURATION_GUIDE.md**

### "I want detailed integration info"
→ **OLLAMA_INTEGRATION.md**

### "I want to modify the code"
→ **ollama_blender_client.py**

### "I need to install the Blender addon"
→ **addon.py**

## 📊 File Sizes

```
Configuration & Code:
  pyproject.toml           <1K   - Project config
  server.py                33K   - MCP server
  addon.py                 77K   - Blender addon
  ollama_blender_client.py 12K   - Main integration
  test_connection.py       4.4K  - Test utility
  start_ollama_blender.sh  1.6K  - Start script

Documentation:
  OLLAMA_INTEGRATION.md    11K   - Complete guide
  TESTING_GUIDE.md         10K   - Testing guide
  README.md                8.9K  - Original README
  README_OLLAMA.md         8.6K  - Ollama docs
  CONFIGURATION_GUIDE.md   8.5K  - Config guide
  demo_examples.md         6.8K  - Examples
  QUICKSTART.md            3.7K  - Quick start
  FILES_OVERVIEW.md        ~8K   - This file
```

## 🎓 Learning Path

### Level 1: Beginner
1. Read **QUICKSTART.md**
2. Run **./start_ollama_blender.sh**
3. Try examples from **demo_examples.md**

### Level 2: Intermediate
1. Read **README_OLLAMA.md**
2. Study **OLLAMA_INTEGRATION.md**
3. Experiment with custom prompts

### Level 3: Advanced
1. Study **ollama_blender_client.py**
2. Read **CONFIGURATION_GUIDE.md**
3. Modify and extend the system

### Level 4: Expert
1. Study **src/blender_mcp/server.py**
2. Add custom tools
3. Integrate with other systems

## 🔍 File Dependencies

```
start_ollama_blender.sh
    ↓ calls
test_connection.py
    ↓ uses
src/blender_mcp/__init__.py
    ↓ imports
src/blender_mcp/server.py
    ↓ connects to
addon.py (in Blender)

start_ollama_blender.sh
    ↓ also calls
ollama_blender_client.py
    ↓ imports
src/blender_mcp/server.py
    ↓ connects to
addon.py (in Blender)
```

## 🚀 Execution Flow

```
1. User runs: ./start_ollama_blender.sh
2. Script checks: test_connection.py
3. Script verifies: Ollama is running
4. Script starts: ollama_blender_client.py
5. Client imports: blender_mcp.server
6. Server connects: Blender addon (addon.py)
7. User types: Natural language prompt
8. Ollama processes: Qwen3:30b LLM
9. Client executes: MCP tool
10. Server sends: Command to Blender
11. Blender executes: Operation
12. Result returns: To user
```

## 📝 Editing Guide

### To Modify AI Behavior
Edit: **ollama_blender_client.py**
- Change `OLLAMA_MODEL`
- Modify `system_prompt`
- Add/remove tools

### To Add Blender Tools
Edit: **src/blender_mcp/server.py**
- Add `@mcp.tool()` function
- Implement tool logic

Then update: **ollama_blender_client.py**
- Add to `AVAILABLE_TOOLS`
- Add to `execute_tool()`

### To Change Configuration
Edit: **pyproject.toml**
- Add dependencies
- Change version
- Modify entry points

Then run: `uv sync`

## 🎯 Common Tasks

### Add a new Python dependency
```bash
# Edit pyproject.toml, add to dependencies list
uv sync
```

### Test connection after Blender restart
```bash
python3 test_connection.py
```

### Clear conversation and start fresh
In the client, type: `reset`

### Check what model is being used
Look in: **ollama_blender_client.py**
Line: `OLLAMA_MODEL = "qwen3:30b"`

### Switch to different Ollama model
Edit **ollama_blender_client.py**:
```python
OLLAMA_MODEL = "llama3:latest"  # or any model
```

## 📞 Support

If you need help:
1. Check **TESTING_GUIDE.md** for troubleshooting
2. Check **OLLAMA_INTEGRATION.md** for detailed info
3. Run `python3 test_connection.py` to diagnose
4. Check file exists and has correct permissions

## ✅ File Checklist

Essential files you need:
- [x] ollama_blender_client.py - Main integration
- [x] src/blender_mcp/server.py - MCP server
- [x] addon.py - Blender addon
- [x] test_connection.py - Testing utility
- [x] pyproject.toml - Configuration
- [x] QUICKSTART.md - Getting started

Nice to have:
- [x] start_ollama_blender.sh - Convenience script
- [x] All documentation files
- [x] demo_examples.md

---

**Now you know every file in the project! 🎉**

Start with **QUICKSTART.md** and have fun!
