#!/bin/bash
# Quick start script for Ollama + Blender integration

echo "============================================================"
echo "Ollama + Blender MCP Quick Start"
echo "============================================================"
echo ""

# Check if Blender is connected
echo "1. Checking Blender connection..."
python3 test_connection.py > /dev/null 2>&1

if [ $? -eq 0 ]; then
    echo "   ✓ Blender is connected"
else
    echo "   ✗ Blender is not connected"
    echo ""
    echo "Please ensure:"
    echo "  1. Blender is running"
    echo "  2. MCP addon is installed and enabled"
    echo "  3. Addon shows 'Server Running'"
    echo ""
    exit 1
fi

# Check if Ollama is running
echo "2. Checking Ollama..."
curl -s http://localhost:11434/api/tags > /dev/null 2>&1

if [ $? -eq 0 ]; then
    echo "   ✓ Ollama is running"
else
    echo "   ✗ Ollama is not running"
    echo ""
    echo "Please start Ollama:"
    echo "  ollama serve"
    echo ""
    exit 1
fi

# Check if qwen3:30b is available
echo "3. Checking for Qwen3:30b model..."
ollama list | grep -q "qwen3:30b"

if [ $? -eq 0 ]; then
    echo "   ✓ Qwen3:30b is available"
else
    echo "   ✗ Qwen3:30b not found"
    echo ""
    echo "Pulling Qwen3:30b model (this may take a while)..."
    ollama pull qwen3:30b
fi

echo ""
echo "============================================================"
echo "✓ All systems ready!"
echo "============================================================"
echo ""
echo "Starting interactive client..."
echo ""

# Run the client
uv run python ollama_blender_client.py
