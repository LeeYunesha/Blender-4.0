# Blender MCP Configuration Guide

This guide will help you configure the Blender MCP server from scratch on any machine.

## Prerequisites

Before you begin, ensure you have:
- Python 3.10 or higher installed
- `uv` package manager installed (recommended) OR `pip`
- Git (optional, for cloning repositories)

## Installation Methods

### Method 1: Using uv (Recommended - Faster)

#### Step 1: Install uv
If you don't have `uv` installed:

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or using Homebrew (macOS)
brew install uv

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

#### Step 2: Navigate to Project Directory
```bash
cd /path/to/blender-mcp-main
```

#### Step 3: Sync Dependencies
```bash
# This reads pyproject.toml and uv.lock, creates .venv, and installs all packages
uv sync
```

#### Step 4: Verify Installation
```bash
# Test that mcp.server.fastmcp imports correctly
uv run python -c "from mcp.server.fastmcp import FastMCP, Context, Image; print('✓ Success!')"

# Test that blender_mcp imports correctly
uv run python -c "import blender_mcp; print('✓ blender_mcp works!')"
```

#### Step 5: Run the Server
```bash
# Run the MCP server
uv run blender-mcp
```

---

### Method 2: Using pip (Traditional)

#### Step 1: Create Virtual Environment (Recommended)
```bash
cd /path/to/blender-mcp-main

# Create virtual environment
python3 -m venv .venv

# Activate it
# macOS/Linux:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate
```

#### Step 2: Upgrade pip
```bash
pip install --upgrade pip
```

#### Step 3: Install the Package
```bash
# Install in editable mode with all dependencies
pip install -e .

# Or install directly from pyproject.toml
pip install .
```

#### Step 4: Verify Installation
```bash
# Test imports
python -c "from mcp.server.fastmcp import FastMCP, Context, Image; print('✓ Success!')"
python -c "import blender_mcp; print('✓ blender_mcp works!')"
```

#### Step 5: Run the Server
```bash
# If virtual environment is activated:
blender-mcp

# Or run directly:
python -m blender_mcp.server
```

---

## Understanding the Configuration

### 1. Project Structure
```
blender-mcp-main/
├── src/
│   └── blender_mcp/
│       ├── __init__.py          # Package initialization
│       └── server.py            # Main MCP server code
├── pyproject.toml               # Project configuration & dependencies
├── uv.lock                      # Locked dependency versions (for uv)
├── addon.py                     # Blender addon file
└── main.py                      # Entry point
```

### 2. Key Configuration Files

#### pyproject.toml
This file defines:
- **Project metadata**: name, version, description
- **Dependencies**: `mcp[cli]>=1.3.0` is the main dependency
- **Entry point**: `blender-mcp = "blender_mcp.server:main"`
- **Python version requirement**: `>=3.10`

#### server.py
This file contains:
- Import: `from mcp.server.fastmcp import FastMCP, Context, Image`
- FastMCP server initialization
- Tools for Blender integration
- Connection management

### 3. Dependencies Explained

The main dependency is `mcp[cli]>=1.3.0`, which automatically installs:
- `mcp` - Model Context Protocol SDK
- `pydantic` - Data validation
- `httpx` - HTTP client
- `uvicorn` - ASGI server
- `typer` - CLI framework
- `starlette` - Web framework
- And other supporting packages

---

## Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'mcp'"

**Solution:**
```bash
# Using uv:
uv sync

# Using pip:
pip install mcp[cli]
# or
pip install -e .
```

### Problem: "Command 'blender-mcp' not found"

**Solution:**
```bash
# Using uv (always use uv run):
uv run blender-mcp

# Using pip (make sure virtual environment is activated):
source .venv/bin/activate  # macOS/Linux
blender-mcp

# Or run directly:
python -m blender_mcp.server
```

### Problem: "Cannot connect to Blender"

**Solution:**
1. Make sure Blender is running
2. Install and enable the Blender addon (`addon.py`)
3. Check that the addon is listening on `localhost:9876`
4. Set environment variables if using different host/port:
   ```bash
   export BLENDER_HOST=localhost
   export BLENDER_PORT=9876
   ```

### Problem: Import errors in IDE/Editor

**Solution:**
- Make sure your IDE is using the correct Python interpreter
- Point it to `.venv/bin/python` (the virtual environment)
- In VS Code: Cmd/Ctrl+Shift+P → "Python: Select Interpreter" → Choose `.venv`

---

## Environment Variables

You can customize the Blender connection using environment variables:

```bash
# Set custom Blender host
export BLENDER_HOST=192.168.1.100

# Set custom Blender port
export BLENDER_PORT=9999

# Then run the server
uv run blender-mcp
```

---

## Running in Different Modes

### Development Mode (with auto-reload)
```bash
# Using uv:
uv run uvicorn blender_mcp.server:mcp --reload

# Using pip (with venv activated):
uvicorn blender_mcp.server:mcp --reload
```

### Production Mode
```bash
# Using uv:
uv run blender-mcp

# Using pip (with venv activated):
blender-mcp
```

---

## Quick Reference: Common Commands

### Using uv (Recommended)
```bash
# Install dependencies
uv sync

# Run server
uv run blender-mcp

# Run any Python script with packages
uv run python your_script.py

# Add a new dependency
uv add package-name

# Update dependencies
uv sync --upgrade
```

### Using pip
```bash
# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -e .

# Run server
blender-mcp

# Add a new dependency (edit pyproject.toml first)
pip install -e .

# Update dependencies
pip install --upgrade -e .
```

---

## Configuration Algorithm (Step-by-Step)

Here's the algorithm you requested:

```
ALGORITHM: Configure Blender MCP

INPUT: Project directory path
OUTPUT: Running MCP server

1. VERIFY Prerequisites
   1.1. Check Python version >= 3.10
        RUN: python3 --version
   1.2. IF using uv:
           Check uv is installed: uv --version
        ELSE IF using pip:
           Check pip is installed: pip3 --version

2. NAVIGATE to project directory
   RUN: cd /path/to/blender-mcp-main

3. INSTALL Dependencies
   IF using uv:
      3.1. RUN: uv sync
      3.2. WAIT for completion
   ELSE IF using pip:
      3.1. CREATE virtual environment
           RUN: python3 -m venv .venv
      3.2. ACTIVATE virtual environment
           macOS/Linux: source .venv/bin/activate
           Windows: .venv\Scripts\activate
      3.3. UPGRADE pip
           RUN: pip install --upgrade pip
      3.4. INSTALL package
           RUN: pip install -e .

4. VERIFY Installation
   IF using uv:
      4.1. RUN: uv run python -c "from mcp.server.fastmcp import FastMCP; print('OK')"
   ELSE:
      4.1. RUN: python -c "from mcp.server.fastmcp import FastMCP; print('OK')"

   IF error:
      GOTO step 3 (reinstall)
   ELSE:
      CONTINUE

5. CONFIGURE Blender Connection (Optional)
   5.1. IF custom host needed:
           SET: export BLENDER_HOST=your_host
   5.2. IF custom port needed:
           SET: export BLENDER_PORT=your_port

6. START Blender
   6.1. Open Blender application
   6.2. Install addon.py from project directory
   6.3. Enable addon in Blender preferences
   6.4. VERIFY addon shows "Server Running" on port 9876

7. RUN MCP Server
   IF using uv:
      7.1. RUN: uv run blender-mcp
   ELSE:
      7.1. ENSURE virtual environment is activated
      7.2. RUN: blender-mcp

8. VERIFY Connection
   8.1. CHECK server logs show "Connected to Blender"
   8.2. IF connection fails:
           - VERIFY Blender is running
           - VERIFY addon is enabled
           - CHECK host/port settings
           - RETRY step 7

9. SUCCESS
   Server is running and connected to Blender

END ALGORITHM
```

---

## Maintenance

### Updating Dependencies
```bash
# Using uv:
uv sync --upgrade

# Using pip:
pip install --upgrade -e .
```

### Checking Installed Packages
```bash
# Using uv:
uv pip list

# Using pip:
pip list
```

### Cleaning Up
```bash
# Remove virtual environment
rm -rf .venv

# Remove cached files
rm -rf src/*.egg-info
rm -rf __pycache__
```

---

## Additional Resources

- MCP Documentation: https://github.com/anthropics/mcp
- uv Documentation: https://github.com/astral-sh/uv
- Blender Python API: https://docs.blender.org/api/current/

---

## Support

If you encounter issues not covered in this guide:
1. Check that all prerequisites are met
2. Verify Python version compatibility
3. Try removing `.venv` and reinstalling
4. Check the error messages carefully
5. Ensure Blender addon is properly installed and running

Good luck with your Blender MCP setup!
