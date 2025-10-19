#!/usr/bin/env python3
"""
Ollama + MCP + Blender Integration
This script connects Ollama LLM (Qwen3:30b) with Blender through MCP server.
"""

import json
import sys
import os
from typing import Dict, Any, List
import requests
from blender_mcp.server import get_blender_connection

# Configuration
OLLAMA_API_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "qwen3:30b"

# Available Blender MCP Tools
AVAILABLE_TOOLS = [
    {
        "name": "get_scene_info",
        "description": "Get detailed information about the current Blender scene including objects, cameras, lights, and render settings",
        "parameters": {}
    },
    {
        "name": "get_object_info",
        "description": "Get detailed information about a specific object in the Blender scene",
        "parameters": {
            "object_name": "string - The name of the object to get information about"
        }
    },
    {
        "name": "execute_blender_code",
        "description": "Execute arbitrary Python code in Blender. Use this to create objects, modify properties, or perform any Blender operation. Break complex operations into smaller steps.",
        "parameters": {
            "code": "string - The Python code to execute in Blender"
        }
    },
    {
        "name": "get_viewport_screenshot",
        "description": "Capture a screenshot of the current Blender 3D viewport",
        "parameters": {
            "max_size": "integer - Maximum size in pixels for the largest dimension (default: 800)"
        }
    },
    {
        "name": "search_polyhaven_assets",
        "description": "Search for assets on Polyhaven (HDRIs, textures, models) with optional filtering",
        "parameters": {
            "asset_type": "string - Type of assets: 'hdris', 'textures', 'models', or 'all'",
            "categories": "string - Optional comma-separated list of categories"
        }
    },
    {
        "name": "download_polyhaven_asset",
        "description": "Download and import a Polyhaven asset into Blender",
        "parameters": {
            "asset_id": "string - The ID of the asset to download",
            "asset_type": "string - The type: 'hdris', 'textures', or 'models'",
            "resolution": "string - Resolution like '1k', '2k', '4k'",
            "file_format": "string - Optional format (hdr/exr for HDRIs, jpg/png for textures)"
        }
    },
    {
        "name": "search_sketchfab_models",
        "description": "Search for 3D models on Sketchfab with optional filtering",
        "parameters": {
            "query": "string - Text to search for",
            "categories": "string - Optional comma-separated categories",
            "count": "integer - Max results (default 20)",
            "downloadable": "boolean - Only downloadable models (default true)"
        }
    },
    {
        "name": "download_sketchfab_model",
        "description": "Download and import a Sketchfab model by its UID",
        "parameters": {
            "uid": "string - The unique identifier of the Sketchfab model"
        }
    },
    {
        "name": "generate_hyper3d_model_via_text",
        "description": "Generate a 3D model using Hyper3D AI from text description",
        "parameters": {
            "text_prompt": "string - Description of the desired model in English",
            "bbox_condition": "list - Optional [length, width, height] ratio"
        }
    }
]

class OllamaBlenderClient:
    def __init__(self, model: str = OLLAMA_MODEL):
        self.model = model
        self.conversation_history = []
        self.blender = None

        # Initialize with system prompt
        self.system_prompt = self._create_system_prompt()

    def _create_system_prompt(self) -> str:
        """Create system prompt with available tools"""
        tools_description = "\n".join([
            f"- {tool['name']}: {tool['description']}\n  Parameters: {tool['parameters']}"
            for tool in AVAILABLE_TOOLS
        ])

        return f"""You are an AI assistant that controls Blender through MCP (Model Context Protocol) tools.

AVAILABLE TOOLS:
{tools_description}

IMPORTANT INSTRUCTIONS:
1. When the user asks you to do something in Blender, use the appropriate tool
2. To use a tool, respond with a JSON object in this format:
   {{"tool": "tool_name", "parameters": {{"param1": "value1", "param2": "value2"}}}}
3. For Python code execution, use the execute_blender_code tool with proper Blender Python API (bpy)
4. Always break complex operations into smaller steps
5. After executing a tool, I will provide you with the result
6. Provide clear explanations of what you're doing

EXAMPLES:

User: "Show me what's in the scene"
You: {{"tool": "get_scene_info", "parameters": {{}}}}

User: "Create a red sphere"
You: {{"tool": "execute_blender_code", "parameters": {{"code": "import bpy\\nbpy.ops.mesh.primitive_uv_sphere_add(location=(0, 0, 0))\\nobj = bpy.context.active_object\\nmat = bpy.data.materials.new(name='Red')\\nmat.diffuse_color = (1, 0, 0, 1)\\nobj.data.materials.append(mat)"}}}}

User: "Get info about the Cube object"
You: {{"tool": "get_object_info", "parameters": {{"object_name": "Cube"}}}}

Always respond with either:
1. A tool call in JSON format
2. A conversational response explaining results or asking for clarification

Be helpful, precise, and creative in using Blender!"""

    def connect_to_blender(self) -> bool:
        """Connect to Blender MCP server"""
        try:
            self.blender = get_blender_connection()
            print("✓ Connected to Blender")
            return True
        except Exception as e:
            print(f"✗ Failed to connect to Blender: {e}")
            return False

    def execute_tool(self, tool_name: str, parameters: Dict[str, Any]) -> str:
        """Execute a Blender MCP tool"""
        try:
            if tool_name == "get_scene_info":
                result = self.blender.send_command("get_scene_info")
                return json.dumps(result, indent=2)

            elif tool_name == "get_object_info":
                result = self.blender.send_command("get_object_info", {"name": parameters.get("object_name")})
                return json.dumps(result, indent=2)

            elif tool_name == "execute_blender_code":
                result = self.blender.send_command("execute_code", {"code": parameters.get("code")})
                return str(result)

            elif tool_name == "get_viewport_screenshot":
                # This returns an image, so we'll just confirm it worked
                result = self.blender.send_command("get_viewport_screenshot", {
                    "max_size": parameters.get("max_size", 800)
                })
                return "Screenshot captured successfully"

            elif tool_name == "search_polyhaven_assets":
                result = self.blender.send_command("search_polyhaven_assets", parameters)
                return str(result)

            elif tool_name == "download_polyhaven_asset":
                result = self.blender.send_command("download_polyhaven_asset", parameters)
                return str(result)

            elif tool_name == "search_sketchfab_models":
                result = self.blender.send_command("search_sketchfab_models", parameters)
                return str(result)

            elif tool_name == "download_sketchfab_model":
                result = self.blender.send_command("download_sketchfab_model", {"uid": parameters.get("uid")})
                return str(result)

            elif tool_name == "generate_hyper3d_model_via_text":
                result = self.blender.send_command("create_rodin_job", {
                    "text_prompt": parameters.get("text_prompt"),
                    "images": None,
                    "bbox_condition": parameters.get("bbox_condition")
                })
                return json.dumps(result)

            else:
                return f"Unknown tool: {tool_name}"

        except Exception as e:
            return f"Error executing tool {tool_name}: {str(e)}"

    def chat_with_ollama(self, user_message: str) -> str:
        """Send message to Ollama and get response"""
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        # Prepare messages with system prompt
        messages = [
            {"role": "system", "content": self.system_prompt}
        ] + self.conversation_history

        # Send to Ollama
        try:
            response = requests.post(
                OLLAMA_API_URL,
                json={
                    "model": self.model,
                    "messages": messages,
                    "stream": False
                },
                timeout=120
            )
            response.raise_for_status()

            result = response.json()
            assistant_message = result["message"]["content"]

            # Add assistant response to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })

            return assistant_message

        except Exception as e:
            return f"Error communicating with Ollama: {str(e)}"

    def process_response(self, response: str) -> tuple[bool, str]:
        """
        Process LLM response and check if it's a tool call
        Returns: (is_tool_call, processed_response)
        """
        # Try to parse as JSON tool call
        try:
            # Look for JSON in the response
            response = response.strip()

            # Try to find JSON object
            if "{" in response and "}" in response:
                start = response.find("{")
                end = response.rfind("}") + 1
                json_str = response[start:end]

                tool_call = json.loads(json_str)

                if "tool" in tool_call:
                    return True, tool_call

        except json.JSONDecodeError:
            pass

        return False, response

    def run_interactive(self):
        """Run interactive chat session"""
        print("=" * 60)
        print("Ollama + Blender MCP Integration")
        print(f"Model: {self.model}")
        print("=" * 60)
        print()

        # Connect to Blender
        if not self.connect_to_blender():
            print("Please ensure Blender is running with the MCP addon enabled.")
            return

        print()
        print("You can now chat with the AI to control Blender!")
        print("Type 'quit', 'exit', or 'q' to exit")
        print("Type 'reset' to clear conversation history")
        print("Type 'scene' for quick scene info")
        print()

        while True:
            try:
                # Get user input
                user_input = input("You: ").strip()

                if not user_input:
                    continue

                # Check for special commands
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("Goodbye!")
                    break

                if user_input.lower() == 'reset':
                    self.conversation_history = []
                    print("✓ Conversation history cleared")
                    continue

                if user_input.lower() == 'scene':
                    result = self.execute_tool("get_scene_info", {})
                    print(f"\nScene Info:\n{result}\n")
                    continue

                # Send to LLM
                print("AI: ", end="", flush=True)
                response = self.chat_with_ollama(user_input)

                # Check if it's a tool call
                is_tool_call, processed = self.process_response(response)

                if is_tool_call:
                    tool_data = processed
                    tool_name = tool_data.get("tool")
                    parameters = tool_data.get("parameters", {})

                    print(f"[Executing: {tool_name}]")

                    # Execute the tool
                    result = self.execute_tool(tool_name, parameters)

                    # Send result back to LLM for interpretation
                    result_message = f"Tool execution result:\n{result}"
                    follow_up = self.chat_with_ollama(result_message)

                    print(f"\n{follow_up}")
                else:
                    print(response)

                print()

            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"\nError: {e}")
                print()

def main():
    """Main entry point"""
    client = OllamaBlenderClient()
    client.run_interactive()

if __name__ == "__main__":
    main()
