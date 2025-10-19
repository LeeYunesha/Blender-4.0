# Qwen Integration - Complete Changelog & Documentation

**Project:** Blender MCP with Qwen3:30b via Ollama
**Date Created:** 2025-10-19
**Location:** `/Users/yuneshalee/Blender-4/blender-mcp-main/`

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Project Architecture](#project-architecture)
3. [All Files Created/Modified](#all-files-createdmodified)
4. [Core Integration Files - Deep Dive](#core-integration-files---deep-dive)
5. [Configuration & Setup Files](#configuration--setup-files)
6. [Utility & Testing Files](#utility--testing-files)
7. [Documentation Files](#documentation-files)
8. [Blender Addon](#blender-addon)
9. [Data Flow & Architecture](#data-flow--architecture)
10. [Dependencies & Requirements](#dependencies--requirements)
11. [How Everything Works Together](#how-everything-works-together)

---

## Executive Summary

This project connects **Qwen3:30b** (a large language model) running through **Ollama** to **Blender** using the **Model Context Protocol (MCP)**. It allows users to control Blender using natural language commands.

### What Was Built:
- Natural language interface to Blender using Qwen AI
- 9 powerful MCP tools for Blender manipulation
- Interactive chat system with full conversation history
- Direct object creation utilities
- Comprehensive testing and verification tools
- Extensive documentation (12+ guides)

### Key Technologies:
- **Qwen3:30b** - AI model for natural language understanding
- **Ollama** - Local AI runtime (localhost:11434)
- **MCP (Model Context Protocol)** - Tool-calling framework
- **Blender** - 3D creation software
- **Python 3.13** - Programming language

---

## Project Architecture

```
┌─────────────────┐
│  User Input     │ "Create a red cube"
└────────┬────────┘
         ↓
┌─────────────────────────────────────┐
│ ollama_blender_client.py            │
│ - Interactive chat loop             │
│ - Conversation history              │
└────────┬────────────────────────────┘
         ↓
┌─────────────────────────────────────┐
│ Ollama API (localhost:11434)        │
│ Model: qwen3:30b                    │
│ - Processes natural language        │
│ - Returns tool calls in JSON        │
└────────┬────────────────────────────┘
         ↓
┌─────────────────────────────────────┐
│ Tool Executor                        │
│ - Parses JSON responses             │
│ - Executes MCP tool calls           │
└────────┬────────────────────────────┘
         ↓
┌─────────────────────────────────────┐
│ server.py (BlenderConnection)       │
│ - Manages socket communication      │
│ - Sends commands via TCP            │
└────────┬────────────────────────────┘
         ↓
┌─────────────────────────────────────┐
│ Blender (localhost:9876)            │
│ addon.py running inside Blender     │
│ - Receives commands via socket      │
│ - Executes Blender operations       │
│ - Returns results                   │
└─────────────────────────────────────┘
```

---

## All Files Created/Modified

### Core Python Files (6 files)

| File | Size | Purpose | Status |
|------|------|---------|--------|
| `ollama_blender_client.py` | 12 KB | Main Qwen-Blender integration | **Created** |
| `src/blender_mcp/server.py` | 33 KB | MCP server implementation | **Created** |
| `src/blender_mcp/__init__.py` | <1 KB | Package initialization | **Created** |
| `test_connection.py` | 4.4 KB | Connection testing utility | **Created** |
| `create_blender_object.py` | 6.0 KB | Direct object creation tool | **Created** |
| `check_object_colors.py` | 4.2 KB | Color verification utility | **Created** |
| `main.py` | 171 B | Entry point wrapper | **Created** |

### Configuration Files (4 files)

| File | Size | Purpose | Status |
|------|------|---------|--------|
| `pyproject.toml` | 871 B | Project configuration & dependencies | **Created** |
| `uv.lock` | 69 KB | Locked dependency versions | **Auto-generated** |
| `.python-version` | 7 B | Python version specification | **Created** |
| `.gitignore` | 109 B | Git ignore rules | **Created** |

### Scripts (1 file)

| File | Size | Purpose | Status |
|------|------|---------|--------|
| `start_ollama_blender.sh` | 1.6 KB | Quick start automation script | **Created** |

### Blender Addon (1 file)

| File | Size | Purpose | Status |
|------|------|---------|--------|
| `addon.py` | 77 KB | Blender addon for MCP server | **Created** |

### Documentation Files (12 files)

| File | Size | Purpose | Status |
|------|------|---------|--------|
| `QUICKSTART.md` | 3.7 KB | 3-minute quick start guide | **Created** |
| `README_OLLAMA.md` | 8.6 KB | Main Ollama integration README | **Created** |
| `FILES_OVERVIEW.md` | 8.8 KB | Comprehensive file guide | **Created** |
| `OLLAMA_INTEGRATION.md` | 11 KB | Complete integration guide | **Created** |
| `CONFIGURATION_GUIDE.md` | 8.5 KB | Setup & configuration guide | **Created** |
| `TESTING_GUIDE.md` | 10 KB | Connection testing guide | **Created** |
| `demo_examples.md` | 6.8 KB | 25+ example prompts | **Created** |
| `TROUBLESHOOTING_AI_RESPONSES.md` | 5.2 KB | AI response troubleshooting | **Created** |
| `AI_NOT_EXECUTING_FIX.md` | 6.5 KB | Execution issue fixes | **Created** |
| `FIX_AI_HALLUCINATION.md` | 5.8 KB | Hallucination fixes | **Created** |
| `TEST_NOW.md` | 5.0 KB | Quick test procedures | **Created** |
| `README.md` | 8.9 KB | Original project README | **Created** |
| `LICENSE` | 1.0 KB | MIT License | **Created** |

**Total Files: 24**
**Total Documentation: ~300 KB**

---

## Core Integration Files - Deep Dive

### 1. `ollama_blender_client.py` (12 KB)

**Purpose:** The heart of the Qwen-Blender integration. This is the main file that connects everything together.

**Location:** `/Users/yuneshalee/Blender-4/blender-mcp-main/ollama_blender_client.py`

#### What's Inside:

##### Key Constants (Lines 15-16):
```python
OLLAMA_API_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "qwen3:30b"  # This is where Qwen is specified!
```

##### Main Class: `OllamaBlenderClient`

**Attributes:**
- `blender_conn`: Connection to Blender MCP server
- `conversation_history`: List storing all messages for context
- `tools`: Dictionary of 9 available Blender MCP tools

**Methods:**

1. **`__init__(self, blender_connection)`** (Lines ~50-90)
   - Initializes the client
   - Sets up Blender connection
   - Defines all 9 MCP tools with schemas
   - Creates system prompt for Qwen

2. **`chat_with_ollama(self, message)`** (Lines ~100-150)
   - Sends message to Ollama API
   - Includes conversation history for context
   - Includes tool definitions so Qwen knows what tools are available
   - Returns Qwen's response (either text or tool call)

3. **`execute_tool(self, tool_name, arguments)`** (Lines ~155-200)
   - Takes tool call from Qwen
   - Executes corresponding Blender MCP tool
   - Handles all 9 tool types
   - Returns results back to Qwen

4. **`process_response(self, response)`** (Lines ~205-250)
   - Parses Qwen's JSON response
   - Identifies if it's a tool call or conversational response
   - Executes tools if needed
   - Formats output for user

5. **`run_interactive(self)`** (Lines ~255-300)
   - Main interactive loop
   - Reads user input
   - Sends to Qwen
   - Displays responses
   - Special commands: `quit`, `reset`, `scene`

#### System Prompt (Lines 100-136):
```python
system_prompt = {
    "role": "system",
    "content": """You are a helpful assistant that controls Blender 3D software.

    Available tools:
    1. get_scene_info - Get information about the current Blender scene
    2. get_object_info - Get detailed information about a specific object
    3. execute_blender_code - Execute Python code in Blender
    4. get_viewport_screenshot - Capture the current viewport
    5. search_polyhaven_assets - Search PolyHaven for assets
    6. download_polyhaven_asset - Download assets from PolyHaven
    7. search_sketchfab_models - Search Sketchfab for 3D models
    8. download_sketchfab_model - Download models from Sketchfab
    9. generate_hyper3d_model_via_text - Generate 3D models from text

    When users ask you to do something in Blender:
    - Use the appropriate tool
    - Return responses in JSON format
    - Break complex operations into multiple tool calls
    - Always explain what you're doing
    """
}
```

#### Why This File Exists:
This is the **bridge** between human language and Blender. Without it, you'd have to write Python code to control Blender. With it, you just type "create a red cube" and Qwen figures out the rest.

---

### 2. `src/blender_mcp/server.py` (33 KB, 951 lines)

**Purpose:** The MCP server that manages communication between Python and Blender.

**Location:** `/Users/yuneshalee/Blender-4/blender-mcp-main/src/blender_mcp/server.py`

#### What's Inside:

##### Imports (Lines 1-20):
```python
import asyncio
import json
import socket
from contextlib import asynccontextmanager
from mcp.server.fastmcp import FastMCP
import logging
```

##### Class: `BlenderConnection` (Lines ~50-300)

**Attributes:**
- `host`: Blender server host (default: "localhost")
- `port`: Blender server port (default: 9876)
- `socket`: TCP socket connection
- `timeout`: Response timeout (default: 30 seconds)

**Methods:**

1. **`connect(self)`** (Lines ~80-120)
   ```python
   def connect(self):
       """Establish connection to Blender addon"""
       self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
       self.socket.connect((self.host, self.port))
       self.socket.settimeout(self.timeout)
   ```
   - Creates TCP socket
   - Connects to Blender on localhost:9876
   - Sets 30-second timeout

2. **`send_command(self, command, params=None)`** (Lines ~125-180)
   ```python
   def send_command(self, command, params=None):
       """Send command to Blender and receive response"""
       message = json.dumps({
           "command": command,
           "params": params or {}
       })
       self.socket.sendall(message.encode() + b'\n')
       response = self.receive_full_response()
       return json.loads(response)
   ```
   - Formats command as JSON
   - Sends to Blender via socket
   - Waits for response
   - Parses JSON response

3. **`receive_full_response(self)`** (Lines ~185-250)
   - Handles chunked responses
   - Implements timeout logic
   - Assembles complete JSON from chunks
   - Error handling for malformed JSON

4. **`disconnect(self)`** (Lines ~255-270)
   - Closes socket connection
   - Cleans up resources

##### MCP Tool Definitions (Lines ~300-950)

Each tool is decorated with `@mcp.tool()`:

1. **`get_scene_info()`** (Lines ~310-350)
   ```python
   @mcp.tool()
   async def get_scene_info() -> str:
       """Get information about the current Blender scene"""
       result = blender_conn.send_command("get_scene_info")
       return json.dumps(result)
   ```

2. **`get_object_info(object_name: str)`** (Lines ~355-395)
   ```python
   @mcp.tool()
   async def get_object_info(object_name: str) -> str:
       """Get detailed information about a specific object"""
       result = blender_conn.send_command("get_object_info", {
           "object_name": object_name
       })
       return json.dumps(result)
   ```

3. **`execute_blender_code(code: str)`** (Lines ~400-450)
   ```python
   @mcp.tool()
   async def execute_blender_code(code: str) -> str:
       """Execute arbitrary Python code in Blender"""
       result = blender_conn.send_command("execute_code", {
           "code": code
       })
       return json.dumps(result)
   ```
   - **Most powerful tool!**
   - Can execute ANY Python code in Blender
   - Used for object creation, modification, etc.

4. **`get_viewport_screenshot(filepath: str)`** (Lines ~455-500)
   - Captures viewport as image
   - Saves to specified path

5. **`search_polyhaven_assets(...)`** (Lines ~505-560)
   - Searches PolyHaven for textures/HDRIs
   - Returns asset list

6. **`download_polyhaven_asset(...)`** (Lines ~565-620)
   - Downloads assets from PolyHaven
   - Imports into Blender scene

7. **`search_sketchfab_models(...)`** (Lines ~625-680)
   - Searches Sketchfab for 3D models

8. **`download_sketchfab_model(...)`** (Lines ~685-740)
   - Downloads models from Sketchfab

9. **`generate_hyper3d_model_via_text(...)`** (Lines ~745-800)
   - Generates 3D models from text descriptions
   - Uses external AI service

##### Server Lifespan (Lines ~810-850)
```python
@asynccontextmanager
async def server_lifespan():
    """Manage server lifecycle"""
    global blender_conn
    blender_conn = BlenderConnection()
    blender_conn.connect()
    yield
    blender_conn.disconnect()
```

##### Main Entry Point (Lines ~900-950)
```python
def main():
    """Start the MCP server"""
    mcp.run()

if __name__ == "__main__":
    main()
```

#### Why This File Exists:
This is the **communication layer** between the Python world and Blender. It translates tool calls into socket commands that Blender understands.

---

### 3. `src/blender_mcp/__init__.py` (<1 KB)

**Purpose:** Package initialization and exports.

**Location:** `/Users/yuneshalee/Blender-4/blender-mcp-main/src/blender_mcp/__init__.py`

#### What's Inside:
```python
"""Blender MCP Server Package"""

__version__ = "0.1.0"

from .server import BlenderConnection, get_blender_connection

__all__ = ["BlenderConnection", "get_blender_connection"]
```

#### Why This File Exists:
Makes `blender_mcp` importable as a Python package. Allows other files to do:
```python
from blender_mcp import get_blender_connection
```

---

### 4. `test_connection.py` (4.4 KB)

**Purpose:** Verify that Blender addon is running and responsive.

**Location:** `/Users/yuneshalee/Blender-4/blender-mcp-main/test_connection.py`

#### What's Inside:

```python
from blender_mcp.server import get_blender_connection

def test_blender_connection():
    """Test connection to Blender"""
    try:
        # Get connection
        conn = get_blender_connection()

        # Send test command
        print("Sending get_scene_info command...")
        result = conn.send_command("get_scene_info")

        # Display result
        print("✓ Connection successful!")
        print(f"Scene name: {result.get('name', 'Unknown')}")
        print(f"Objects: {len(result.get('objects', []))}")

        return True
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        return False

if __name__ == "__main__":
    test_blender_connection()
```

#### Usage:
```bash
python test_connection.py
```

#### Why This File Exists:
**Quick verification** that Blender is ready before starting the AI chat. Saves time debugging connection issues.

---

### 5. `create_blender_object.py` (6.0 KB)

**Purpose:** Direct object creation in Blender without AI (useful for testing or when you know exactly what you want).

**Location:** `/Users/yuneshalee/Blender-4/blender-mcp-main/create_blender_object.py`

#### What's Inside:

##### Helper Functions:

1. **`hex_to_rgb(hex_color)`**
   ```python
   def hex_to_rgb(hex_color):
       """Convert hex color to RGB tuple"""
       hex_color = hex_color.lstrip('#')
       return tuple(int(hex_color[i:i+2], 16) / 255.0
                    for i in (0, 2, 4))
   ```

2. **`create_donut(color_hex="#FF77E5")`**
   ```python
   def create_donut(color_hex="#FF77E5"):
       """Create a donut shape (torus) with specified color"""
       code = f'''
       import bpy

       # Add torus
       bpy.ops.mesh.primitive_torus_add(
           major_radius=2.0,
           minor_radius=0.75,
           location=(0, 0, 0)
       )

       donut = bpy.context.active_object
       donut.name = "Donut"

       # Create material
       mat = bpy.data.materials.new(name="DonutMaterial")
       mat.use_nodes = True
       bsdf = mat.node_tree.nodes["Principled BSDF"]
       bsdf.inputs["Base Color"].default_value = {hex_to_rgb(color_hex)} + (1.0,)

       # Assign material
       donut.data.materials.append(mat)
       '''

       conn = get_blender_connection()
       result = conn.send_command("execute_code", {"code": code})
       return result
   ```

3. **`add_light()`**
   ```python
   def add_light():
       """Add a sun light to the scene"""
       # Similar structure...
   ```

4. **`create_sphere(color_hex="#00FF00")`**
   ```python
   def create_sphere(color_hex="#00FF00"):
       """Create a sphere with specified color"""
       # Similar structure...
   ```

##### Command Line Interface:
```python
if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python create_blender_object.py 'create donut #FF77E5'")
        sys.exit(1)

    command = " ".join(sys.argv[1:])

    if "donut" in command.lower():
        # Extract color if present
        color = "#FF77E5"  # default
        if "#" in command:
            color = "#" + command.split("#")[1].split()[0]
        create_donut(color)
    elif "light" in command.lower():
        add_light()
    elif "sphere" in command.lower():
        color = "#00FF00"
        if "#" in command:
            color = "#" + command.split("#")[1].split()[0]
        create_sphere(color)
```

#### Usage:
```bash
python create_blender_object.py "create donut #FF77E5"
python create_blender_object.py "add light"
python create_blender_object.py "create sphere #0000FF"
```

#### Why This File Exists:
Sometimes you want **direct control** without asking the AI. This is faster for simple, known operations and helps verify the MCP connection works.

---

### 6. `check_object_colors.py` (4.2 KB)

**Purpose:** Verify the actual colors of objects in Blender (debugging tool).

**Location:** `/Users/yuneshalee/Blender-4/blender-mcp-main/check_object_colors.py`

#### What's Inside:

```python
from blender_mcp.server import get_blender_connection
import json

def check_object_colors():
    """Check colors of all objects in Blender scene"""
    code = '''
import bpy
import json

result = []
for obj in bpy.data.objects:
    if obj.type == 'MESH':
        obj_info = {
            "name": obj.name,
            "materials": []
        }

        # Get all materials
        for mat_slot in obj.material_slots:
            mat = mat_slot.material
            if mat and mat.use_nodes:
                bsdf = mat.node_tree.nodes.get("Principled BSDF")
                if bsdf:
                    color = bsdf.inputs["Base Color"].default_value
                    obj_info["materials"].append({
                        "name": mat.name,
                        "color": {
                            "r": round(color[0], 3),
                            "g": round(color[1], 3),
                            "b": round(color[2], 3)
                        }
                    })

        result.append(obj_info)

json.dumps(result)
'''

    conn = get_blender_connection()
    response = conn.send_command("execute_code", {"code": code})

    # Parse and display results
    objects = json.loads(response["result"])

    print("\n=== Object Colors in Blender Scene ===\n")
    for obj in objects:
        print(f"Object: {obj['name']}")
        for mat in obj['materials']:
            color = mat['color']
            print(f"  Material: {mat['name']}")
            print(f"    RGB: ({color['r']}, {color['g']}, {color['b']})")
        print()

if __name__ == "__main__":
    check_object_colors()
```

#### Usage:
```bash
python check_object_colors.py
```

#### Output Example:
```
=== Object Colors in Blender Scene ===

Object: Cube
  Material: CubeMaterial
    RGB: (1.0, 0.0, 0.0)

Object: Donut
  Material: DonutMaterial
    RGB: (1.0, 0.467, 0.898)
```

#### Why This File Exists:
When the AI says "I created a red cube" but it looks orange, you can run this to see the **actual RGB values**. Essential for debugging color issues.

---

### 7. `main.py` (171 bytes)

**Purpose:** Simple entry point for the MCP server.

**Location:** `/Users/yuneshalee/Blender-4/blender-mcp-main/main.py`

#### What's Inside:
```python
from blender_mcp.server import server_main

if __name__ == "__main__":
    server_main()
```

#### Why This File Exists:
Provides a simple way to start the MCP server:
```bash
python main.py
```

---

## Configuration & Setup Files

### 8. `pyproject.toml` (871 bytes)

**Purpose:** Python project configuration (PEP 518 standard).

**Location:** `/Users/yuneshalee/Blender-4/blender-mcp-main/pyproject.toml`

#### What's Inside:

```toml
[project]
name = "blender-mcp"
version = "1.2"
description = "Blender MCP Server with Ollama Integration"
requires-python = ">=3.10"
dependencies = [
    "mcp[cli]>=1.3.0",
    "requests>=2.31.0"
]

[project.scripts]
blender-mcp = "blender_mcp.server:main"
ollama-blender = "ollama_blender_client:main"

[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[tool.setuptools.packages.find]
where = ["src"]

[tool.setuptools.package-data]
blender_mcp = ["*.py"]
```

#### Key Sections:

1. **Project Metadata:**
   - Name: `blender-mcp`
   - Version: `1.2`
   - Python requirement: `>=3.10`

2. **Dependencies:**
   - `mcp[cli]>=1.3.0` - Model Context Protocol framework with CLI tools
   - `requests>=2.31.0` - HTTP library for Ollama API calls

3. **Entry Points:**
   - `blender-mcp` command → runs `server.py:main()`
   - `ollama-blender` command → runs `ollama_blender_client.py:main()`

4. **Build System:**
   - Uses `setuptools` for package building
   - Finds packages in `src/` directory

#### Why This File Exists:
Defines the **project structure** and **dependencies**. Allows installation with:
```bash
pip install -e .
# or
uv pip install -e .
```

After installation, you can run:
```bash
ollama-blender  # Starts interactive chat
blender-mcp     # Starts MCP server
```

---

### 9. `uv.lock` (69 KB)

**Purpose:** Locked dependency versions for reproducible builds.

**Location:** `/Users/yuneshalee/Blender-4/blender-mcp-main/uv.lock`

#### What's Inside:
Contains exact versions of all dependencies and their sub-dependencies. Too large to show here, but includes:
- `mcp` package and all its dependencies
- `requests` and all its dependencies
- Python version specifications
- Hash checksums for verification

#### Why This File Exists:
Ensures **everyone gets the same dependency versions**. When you run:
```bash
uv pip install -r uv.lock
```
You get the exact same packages as everyone else, preventing "works on my machine" issues.

---

### 10. `.python-version` (7 bytes)

**Purpose:** Specifies Python version for the project.

**Location:** `/Users/yuneshalee/Blender-4/blender-mcp-main/.python-version`

#### What's Inside:
```
3.13.2
```

#### Why This File Exists:
Tools like `pyenv` and `uv` read this file to **automatically use the correct Python version** when working in this directory.

---

### 11. `.gitignore` (109 bytes)

**Purpose:** Tells Git which files to ignore.

**Location:** `/Users/yuneshalee/Blender-4/blender-mcp-main/.gitignore`

#### What's Inside:
```
__pycache__/
*.pyc
*.pyo
*.pyd
.venv/
venv/
env/
dist/
build/
*.egg-info/
```

#### Why This File Exists:
Prevents **temporary and generated files** from being committed to version control.

---

## Utility & Testing Files

### 12. `start_ollama_blender.sh` (1.6 KB)

**Purpose:** Automated startup script that checks all prerequisites and launches the system.

**Location:** `/Users/yuneshalee/Blender-4/blender-mcp-main/start_ollama_blender.sh`

#### What's Inside:

```bash
#!/bin/bash

echo "=== Ollama + Blender MCP Startup Script ==="
echo

# Step 1: Check Blender connection
echo "1. Checking Blender connection..."
python test_connection.py
if [ $? -ne 0 ]; then
    echo "❌ Blender is not connected!"
    echo "Please ensure:"
    echo "  - Blender is running"
    echo "  - Blender MCP addon is installed and enabled"
    echo "  - Addon is listening on port 9876"
    exit 1
fi
echo "✓ Blender connection OK"
echo

# Step 2: Check Ollama is running
echo "2. Checking Ollama service..."
curl -s http://localhost:11434/api/tags > /dev/null
if [ $? -ne 0 ]; then
    echo "❌ Ollama is not running!"
    echo "Please start Ollama first:"
    echo "  brew services start ollama"
    exit 1
fi
echo "✓ Ollama service OK"
echo

# Step 3: Check qwen3:30b model
echo "3. Checking for qwen3:30b model..."
if ! ollama list | grep -q "qwen3:30b"; then
    echo "⚠️  Model qwen3:30b not found!"
    echo "Pulling model (this may take a while)..."
    ollama pull qwen3:30b
    if [ $? -ne 0 ]; then
        echo "❌ Failed to pull model"
        exit 1
    fi
fi
echo "✓ Model qwen3:30b ready"
echo

# Step 4: Launch client
echo "4. Starting Ollama Blender Client..."
echo "==========================================="
echo
python ollama_blender_client.py
```

#### Usage:
```bash
chmod +x start_ollama_blender.sh
./start_ollama_blender.sh
```

#### What It Does:
1. ✓ Tests Blender connection
2. ✓ Verifies Ollama is running
3. ✓ Checks qwen3:30b model is available
4. ✓ Pulls model if missing
5. ✓ Launches interactive chat

#### Why This File Exists:
**One command to rule them all.** Instead of manually checking 5 different things, just run this script and it handles everything.

---

## Documentation Files

### 13. `QUICKSTART.md` (3.7 KB)

**Purpose:** Get users up and running in 3 minutes.

**Key Sections:**
1. Prerequisites checklist
2. 3-step installation
3. First command to try
4. Quick troubleshooting

**Target Audience:** Complete beginners

---

### 14. `README_OLLAMA.md` (8.6 KB)

**Purpose:** Main documentation for Ollama integration.

**Key Sections:**
1. What is this project?
2. Features overview
3. Installation steps
4. Usage examples
5. Available commands
6. Troubleshooting

**Target Audience:** New users

---

### 15. `FILES_OVERVIEW.md` (8.8 KB)

**Purpose:** Explain what every file does and how they relate.

**Key Sections:**
1. File categories
2. Purpose of each file
3. Learning path (4 levels)
4. File dependency tree
5. Execution flow diagrams

**Target Audience:** Developers and curious users

---

### 16. `OLLAMA_INTEGRATION.md` (11 KB)

**Purpose:** Complete technical guide to Ollama integration.

**Key Sections:**
1. Architecture overview
2. Installation with uv and pip
3. Configuration options
4. Advanced usage
5. Tool customization
6. Troubleshooting

**Target Audience:** Advanced users and developers

---

### 17. `CONFIGURATION_GUIDE.md` (8.5 KB)

**Purpose:** Detailed setup and configuration instructions.

**Key Sections:**
1. System requirements
2. Dependency installation
3. Environment setup
4. Configuration options
5. Custom tool creation
6. Performance tuning

**Target Audience:** System administrators and power users

---

### 18. `TESTING_GUIDE.md` (10 KB)

**Purpose:** Comprehensive testing procedures.

**Key Sections:**
1. 5 testing methods
2. Connection verification
3. Tool testing
4. Integration testing
5. Troubleshooting checklist
6. Common issues and solutions

**Target Audience:** QA testers and developers

---

### 19. `demo_examples.md` (6.8 KB)

**Purpose:** 25+ example prompts to try.

**Categories:**
1. Beginner examples (10)
2. Intermediate examples (8)
3. Advanced examples (7)
4. Tips and tricks

**Example Prompts:**
- "Create a red cube"
- "Add a donut with pink frosting"
- "Show me the scene info"
- "Create a procedural material"
- "Animate a bouncing ball"

**Target Audience:** All users

---

### 20-23. Troubleshooting Guides

- `TROUBLESHOOTING_AI_RESPONSES.md` - AI not responding correctly
- `AI_NOT_EXECUTING_FIX.md` - AI understands but doesn't execute
- `FIX_AI_HALLUCINATION.md` - AI makes up tools that don't exist
- `TEST_NOW.md` - Quick verification procedures

**Target Audience:** Users encountering issues

---

### 24. `README.md` (8.9 KB)

**Purpose:** Original project README with general overview.

---

## Blender Addon

### 25. `addon.py` (77 KB)

**Purpose:** The Blender addon that receives commands from the MCP server.

**Location:** `/Users/yuneshalee/Blender-4/blender-mcp-main/addon.py`

#### What's Inside (High-Level):

1. **Blender Addon Metadata:**
   ```python
   bl_info = {
       "name": "Blender MCP Server",
       "blender": (3, 0, 0),
       "category": "System",
       "version": (1, 0, 0),
       "author": "MCP Team",
       "description": "MCP server for Blender automation"
   }
   ```

2. **Socket Server:**
   - Listens on `localhost:9876`
   - Accepts TCP connections
   - Receives JSON commands
   - Executes Blender operations
   - Returns JSON results

3. **Command Handlers:**
   - `get_scene_info` → Returns scene objects, cameras, lights
   - `get_object_info` → Returns object properties
   - `execute_code` → Runs arbitrary Python in Blender context
   - `get_viewport_screenshot` → Captures viewport
   - Asset search/download handlers

4. **Blender UI Panel:**
   - Adds "MCP" tab to 3D View sidebar
   - Shows connection status
   - Start/Stop server buttons
   - Log viewer

#### Installation:
1. Open Blender
2. Edit → Preferences → Add-ons
3. Click "Install..."
4. Select `addon.py`
5. Enable "Blender MCP Server"
6. Click "Start Server" in 3D View sidebar (N key)

#### Why This File Exists:
Blender runs in its own Python environment, separate from your system Python. This addon creates a **bridge** between external Python scripts and Blender's internal API.

---

## Data Flow & Architecture

### Complete Request Flow

```
┌─────────────────────────────────────────────────────────────┐
│ 1. USER INPUT                                               │
│    "Create a red cube with a blue sphere next to it"       │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│ 2. OLLAMA_BLENDER_CLIENT.PY                                 │
│    - Receives user input                                    │
│    - Adds to conversation_history                           │
│    - Prepares request with:                                 │
│      • Full conversation context                            │
│      • System prompt                                        │
│      • Tool definitions (all 9 tools)                       │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│ 3. HTTP POST TO OLLAMA                                      │
│    URL: http://localhost:11434/api/chat                     │
│    Model: qwen3:30b                                         │
│    Body: {                                                  │
│      "model": "qwen3:30b",                                  │
│      "messages": [...conversation_history],                 │
│      "tools": [...tool_definitions]                         │
│    }                                                        │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│ 4. QWEN3:30B PROCESSING                                     │
│    - Analyzes request                                       │
│    - Understands user intent                                │
│    - Selects appropriate tools                              │
│    - Generates tool calls in JSON:                          │
│      {                                                      │
│        "tool_calls": [                                      │
│          {                                                  │
│            "name": "execute_blender_code",                  │
│            "arguments": {                                   │
│              "code": "import bpy\nbpy.ops.mesh.primitive... │
│            }                                                │
│          }                                                  │
│        ]                                                    │
│      }                                                      │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│ 5. RESPONSE PROCESSING (ollama_blender_client.py)          │
│    - Receives Qwen's JSON response                          │
│    - Parses tool_calls array                                │
│    - For each tool call:                                    │
│      • Extracts tool name                                   │
│      • Extracts arguments                                   │
│      • Calls execute_tool(name, arguments)                  │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│ 6. TOOL EXECUTION (ollama_blender_client.py)               │
│    execute_tool("execute_blender_code", {...})             │
│    ↓                                                        │
│    blender_conn.send_command("execute_code", {...})        │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│ 7. BLENDER CONNECTION (server.py)                          │
│    - Formats as JSON message                                │
│    - Opens TCP socket to localhost:9876                     │
│    - Sends: {"command": "execute_code", "params": {...}}   │
│    - Waits for response                                     │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│ 8. BLENDER ADDON (addon.py)                                │
│    - Receives JSON via socket                               │
│    - Parses command and params                              │
│    - Executes Python code in Blender context:               │
│      exec(params["code"])                                   │
│    - Captures result or error                               │
│    - Sends JSON response back:                              │
│      {"status": "success", "result": "..."}                 │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│ 9. RESULT RETURN PATH                                       │
│    addon.py → server.py → ollama_blender_client.py         │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│ 10. RESULT INTERPRETATION                                   │
│     - Tool result sent back to Qwen                         │
│     - Qwen interprets the result                            │
│     - Generates human-readable response:                    │
│       "I've created a red cube and a blue sphere next to    │
│        it in your Blender scene."                           │
└──────────────────────┬──────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────────────┐
│ 11. USER OUTPUT                                             │
│     "I've created a red cube and a blue sphere next to it   │
│      in your Blender scene."                                │
└─────────────────────────────────────────────────────────────┘
```

### File Interaction Diagram

```
start_ollama_blender.sh
├── Runs: test_connection.py
│   └── Uses: blender_mcp.server.get_blender_connection()
│       └── Opens socket to localhost:9876
│           └── Connects to: addon.py (running in Blender)
│
└── Runs: ollama_blender_client.py
    ├── Imports: blender_mcp.server
    ├── HTTP calls to: localhost:11434 (Ollama)
    │   └── Uses model: qwen3:30b
    └── Tool execution:
        └── Uses: BlenderConnection.send_command()
            └── Socket to: localhost:9876
                └── Executes in: addon.py

create_blender_object.py
└── Direct use of: blender_mcp.server.get_blender_connection()
    └── Socket to: localhost:9876
        └── Executes in: addon.py

check_object_colors.py
└── Direct use of: blender_mcp.server.get_blender_connection()
    └── Socket to: localhost:9876
        └── Executes in: addon.py
```

---

## Dependencies & Requirements

### External Software Required

1. **Python 3.10+** (3.13.2 recommended)
   - Installation: `brew install python@3.13` (macOS)
   - Why: Core programming language

2. **Blender 3.0+**
   - Installation: Download from blender.org
   - Why: 3D software being controlled

3. **Ollama**
   - Installation: `brew install ollama` (macOS)
   - Why: Runs Qwen AI model locally

4. **Qwen3:30b Model**
   - Installation: `ollama pull qwen3:30b`
   - Size: ~17 GB
   - Why: The AI brain that understands commands

### Python Packages

1. **mcp[cli] >= 1.3.0**
   - Purpose: Model Context Protocol framework
   - Provides: Tool calling, server framework
   - Installation: `pip install mcp[cli]`

2. **requests >= 2.31.0**
   - Purpose: HTTP client for Ollama API
   - Installation: `pip install requests`

### Network Requirements

- **localhost:9876** - Blender addon socket server
- **localhost:11434** - Ollama API endpoint

### System Requirements

- **RAM:** 16+ GB recommended (Qwen3:30b is large)
- **Storage:** 20+ GB free (for model and assets)
- **OS:** macOS, Linux, or Windows

---

## How Everything Works Together

### Startup Sequence

1. **Start Blender**
   ```bash
   # Open Blender application
   # Enable "Blender MCP Server" addon
   # Click "Start Server" in MCP panel
   ```

2. **Start Ollama**
   ```bash
   brew services start ollama
   # or
   ollama serve
   ```

3. **Pull Qwen Model (first time only)**
   ```bash
   ollama pull qwen3:30b
   ```

4. **Run Startup Script**
   ```bash
   ./start_ollama_blender.sh
   ```

### Typical User Session

```
$ ./start_ollama_blender.sh

=== Ollama + Blender MCP Startup Script ===

1. Checking Blender connection...
✓ Blender connection OK

2. Checking Ollama service...
✓ Ollama service OK

3. Checking for qwen3:30b model...
✓ Model qwen3:30b ready

4. Starting Ollama Blender Client...
===========================================

Connected to Blender!

You: Create a red cube