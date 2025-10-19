# Testing Guide: MCP Server Connection to Blender

This guide shows you multiple ways to test if your MCP server is properly connected to Blender.

## Quick Test Methods

### Method 1: Using the Test Script (Easiest)

I've created a simple test script for you. Run it anytime to check the connection:

```bash
# Navigate to project directory
cd /Users/yuneshalee/Blender-4/blender-mcp-main

# Run the test script
python3 test_connection.py
```

**What it does:**
1. Attempts to connect to Blender on localhost:9876
2. Sends a `get_scene_info` command
3. Waits for a response
4. Reports success or failure with details

**Expected Output (Success):**
```
============================================================
Blender MCP Connection Test
============================================================

1. Testing connection to Blender at localhost:9876...
   ✓ Connection established!

2. Sending test command (get_scene_info)...
   ✓ Command sent!

3. Waiting for response...
   ✓ Response received!

4. Response details:
   Status: success
   Scene: Scene
   Objects: 3
   Active Camera: Camera

============================================================
✓ SUCCESS! MCP Server can communicate with Blender!
============================================================
```

**Expected Output (Failure):**
```
============================================================
Blender MCP Connection Test
============================================================

1. Testing connection to Blender at localhost:9876...
   ✗ Connection refused!

============================================================
✗ FAILED! Cannot connect to Blender
============================================================

Possible reasons:
  1. Blender is not running
  2. Blender addon is not installed or enabled
  3. Addon is not running on port 9876
```

---

### Method 2: Using the MCP Server Directly

Run the MCP server and watch the startup logs:

```bash
# Using uv:
uv run blender-mcp

# Using pip (with venv activated):
blender-mcp
```

**What to look for in the logs:**

✓ **Success** - You should see:
```
2025-10-19 16:54:18,256 - BlenderMCPServer - INFO - BlenderMCP server starting up
2025-10-19 16:54:18,258 - BlenderMCPServer - INFO - Connected to Blender at localhost:9876
2025-10-19 16:54:18,258 - BlenderMCPServer - INFO - Created new persistent connection to Blender
2025-10-19 16:54:18,258 - BlenderMCPServer - INFO - Successfully connected to Blender on startup
```

✗ **Failure** - You might see:
```
2025-10-19 16:54:18,256 - BlenderMCPServer - INFO - BlenderMCP server starting up
2025-10-19 16:54:18,258 - BlenderMCPServer - WARNING - Could not connect to Blender on startup
2025-10-19 16:54:18,258 - BlenderMCPServer - WARNING - Make sure the Blender addon is running
```

---

### Method 3: Manual Socket Test

Test the connection using Python interactively:

```bash
python3
```

Then run this code:

```python
import socket
import json

# Create and connect
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(("localhost", 9876))
print("✓ Connected!")

# Send a command
command = {"type": "get_scene_info", "params": {}}
sock.sendall(json.dumps(command).encode('utf-8'))
print("✓ Command sent!")

# Receive response
sock.settimeout(10)
data = sock.recv(8192)
response = json.loads(data.decode('utf-8'))
print(f"✓ Response: {response}")

sock.close()
```

**Expected Output:**
```python
✓ Connected!
✓ Command sent!
✓ Response: {'status': 'success', 'result': {'scene_name': 'Scene', 'object_count': 3, ...}}
```

---

### Method 4: Check Blender Addon Status

In Blender itself, verify the addon is running:

1. **Open Blender**
2. **Go to:** Edit → Preferences → Add-ons
3. **Search for:** "MCP" or "Blender MCP Server"
4. **Check:** The checkbox should be enabled
5. **Look for panel:** In the 3D Viewport, press `N` to open the sidebar
6. **Find:** "BlenderMCP" tab
7. **Verify:** It should show "Server Running" and "Port: 9876"

**Visual Checklist:**
- ✓ Addon is enabled in preferences
- ✓ "Server Running" status is shown
- ✓ Port number is 9876 (or your custom port)
- ✓ No error messages displayed

---

### Method 5: Network Port Check

Check if the port is actually listening:

```bash
# macOS/Linux
lsof -i :9876

# Or using netstat
netstat -an | grep 9876

# Windows
netstat -an | findstr 9876
```

**Expected Output:**
```
Python    12345 user    4u  IPv4  0x... TCP localhost:9876 (LISTEN)
```

If you see output, the port is open and listening. If not, Blender addon is not running.

---

## Checklist: Ensuring Connection Works

Use this checklist to troubleshoot connection issues:

### Pre-flight Checklist

- [ ] **Blender is running**
  - Open Blender application

- [ ] **Addon is installed**
  - Edit → Preferences → Add-ons → Install
  - Select `addon.py` from project directory

- [ ] **Addon is enabled**
  - Search for "Blender MCP Server" in Add-ons
  - Check the checkbox to enable it

- [ ] **Addon shows "Server Running"**
  - Press `N` in 3D Viewport
  - Look for "BlenderMCP" tab
  - Verify "Server Running" status

- [ ] **Port 9876 is not blocked**
  - No firewall blocking the port
  - No other application using port 9876

- [ ] **Python packages are installed**
  - Run: `uv run python -c "import mcp"`
  - Should not show import errors

### Testing Checklist

Run through these tests in order:

1. [ ] **Port is listening**
   ```bash
   lsof -i :9876
   ```
   Should show Blender/Python listening

2. [ ] **Test script passes**
   ```bash
   python3 test_connection.py
   ```
   Should show "✓ SUCCESS!"

3. [ ] **MCP server connects on startup**
   ```bash
   uv run blender-mcp
   ```
   Should show "Successfully connected to Blender"

4. [ ] **Can send commands**
   Test using the interactive Python method above

---

## Common Issues and Solutions

### Issue 1: "Connection Refused"

**Symptoms:**
```
ConnectionRefusedError: [Errno 61] Connection refused
```

**Causes & Solutions:**

1. **Blender not running**
   - Solution: Open Blender

2. **Addon not installed**
   - Solution: Install `addon.py` in Blender preferences

3. **Addon not enabled**
   - Solution: Enable the addon in preferences

4. **Addon crashed**
   - Solution: Restart Blender and re-enable addon

### Issue 2: "Connection Timeout"

**Symptoms:**
```
socket.timeout: timed out
```

**Causes & Solutions:**

1. **Blender is busy/frozen**
   - Solution: Wait or restart Blender

2. **Firewall blocking connection**
   - Solution: Allow Python/Blender through firewall

3. **Wrong port number**
   - Solution: Check addon shows port 9876

### Issue 3: "No Response from Blender"

**Symptoms:**
- Connection works but no data received

**Causes & Solutions:**

1. **Addon error/crash**
   - Solution: Check Blender Console (Window → Toggle System Console)
   - Look for Python errors
   - Restart Blender

2. **Blender executing long operation**
   - Solution: Wait for operation to complete
   - Try simpler command

### Issue 4: "Server Running" but Can't Connect

**Symptoms:**
- Addon shows "Server Running"
- But connection still fails

**Causes & Solutions:**

1. **Addon using different port**
   - Solution: Check port number in addon panel
   - Set environment variable: `export BLENDER_PORT=<port>`

2. **Addon bound to different host**
   - Solution: Check if listening on 0.0.0.0 or 127.0.0.1
   - Try: `export BLENDER_HOST=127.0.0.1`

3. **Multiple Blender instances**
   - Solution: Close all Blender instances
   - Start fresh with one instance

---

## Advanced Testing

### Test All MCP Tools

Once connected, you can test individual tools:

```python
from blender_mcp.server import get_blender_connection

# Get connection
blender = get_blender_connection()

# Test 1: Get scene info
result = blender.send_command("get_scene_info")
print(f"Scene info: {result}")

# Test 2: Get object info
result = blender.send_command("get_object_info", {"name": "Cube"})
print(f"Object info: {result}")

# Test 3: Execute code
result = blender.send_command("execute_code", {"code": "print('Hello from Blender!')"})
print(f"Code result: {result}")
```

### Monitor Connection Health

Create a monitoring script:

```python
import time
from blender_mcp.server import get_blender_connection

while True:
    try:
        blender = get_blender_connection()
        result = blender.send_command("get_scene_info")
        print(f"✓ Connected - Objects: {result.get('object_count')}")
    except Exception as e:
        print(f"✗ Connection failed: {e}")

    time.sleep(5)  # Check every 5 seconds
```

---

## Testing Workflow

Here's a recommended testing workflow:

```
1. Start Blender
   └─> Open Blender application

2. Verify Addon
   └─> Check addon is enabled and shows "Server Running"

3. Quick Test
   └─> Run: python3 test_connection.py
   └─> Should show SUCCESS

4. Start MCP Server
   └─> Run: uv run blender-mcp
   └─> Check logs show "Connected to Blender"

5. Test Tools
   └─> Use MCP client to call tools
   └─> Verify commands work

6. Monitor
   └─> Watch logs for any errors
   └─> Test connection periodically
```

---

## Quick Reference

### Test Commands

```bash
# Quick connection test
python3 test_connection.py

# Check if port is listening
lsof -i :9876

# Start MCP server with verbose logs
uv run blender-mcp

# Test imports
uv run python -c "from mcp.server.fastmcp import FastMCP; print('OK')"

# Test blender_mcp import
uv run python -c "import blender_mcp; print('OK')"
```

### Expected Behavior

| Component | Status | Indicator |
|-----------|--------|-----------|
| Blender | Running | Application window open |
| Addon | Enabled | Checkbox in preferences |
| Server | Running | "Server Running" in panel |
| Port | Listening | `lsof -i :9876` shows output |
| Connection | Working | test_connection.py shows SUCCESS |
| MCP Server | Connected | Logs show "Successfully connected" |

---

## Summary

You now have multiple ways to test your MCP server connection:

1. **test_connection.py** - Automated test script (recommended)
2. **MCP server logs** - Watch startup messages
3. **Manual Python test** - Interactive testing
4. **Blender addon panel** - Visual status check
5. **Port check** - Network-level verification

Always start with the test script for quick verification, then check Blender addon status if issues arise.

Happy testing! 🚀
