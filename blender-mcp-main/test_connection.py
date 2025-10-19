#!/usr/bin/env python3
"""
Simple script to test if MCP server can connect to Blender.
Run this script to verify your setup is working correctly.
"""

import socket
import json
import sys

# Configuration
BLENDER_HOST = "localhost"
BLENDER_PORT = 9876

def test_connection():
    """Test connection to Blender addon socket server"""
    print("=" * 60)
    print("Blender MCP Connection Test")
    print("=" * 60)
    print()

    print(f"1. Testing connection to Blender at {BLENDER_HOST}:{BLENDER_PORT}...")

    try:
        # Create socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)

        # Try to connect
        sock.connect((BLENDER_HOST, BLENDER_PORT))
        print("   ✓ Connection established!")
        print()

        # Test 1: Send a simple command
        print("2. Sending test command (get_scene_info)...")
        command = {
            "type": "get_scene_info",
            "params": {}
        }

        sock.sendall(json.dumps(command).encode('utf-8'))
        print("   ✓ Command sent!")
        print()

        # Receive response
        print("3. Waiting for response...")
        sock.settimeout(10)

        chunks = []
        while True:
            try:
                chunk = sock.recv(8192)
                if not chunk:
                    break
                chunks.append(chunk)

                # Try to parse complete JSON
                try:
                    data = b''.join(chunks)
                    response = json.loads(data.decode('utf-8'))
                    break
                except json.JSONDecodeError:
                    continue
            except socket.timeout:
                break

        if chunks:
            response_data = b''.join(chunks)
            response = json.loads(response_data.decode('utf-8'))

            print("   ✓ Response received!")
            print()
            print("4. Response details:")
            print(f"   Status: {response.get('status', 'unknown')}")

            if response.get('status') == 'success':
                result = response.get('result', {})
                print(f"   Scene: {result.get('scene_name', 'N/A')}")
                print(f"   Objects: {result.get('object_count', 'N/A')}")
                print(f"   Active Camera: {result.get('active_camera', 'N/A')}")
                print()
                print("=" * 60)
                print("✓ SUCCESS! MCP Server can communicate with Blender!")
                print("=" * 60)
                return True
            else:
                print(f"   Error: {response.get('message', 'Unknown error')}")
                print()
                print("=" * 60)
                print("✗ FAILED! Received error response from Blender")
                print("=" * 60)
                return False
        else:
            print("   ✗ No response received from Blender")
            print()
            print("=" * 60)
            print("✗ FAILED! No response from Blender")
            print("=" * 60)
            return False

    except ConnectionRefusedError:
        print("   ✗ Connection refused!")
        print()
        print("=" * 60)
        print("✗ FAILED! Cannot connect to Blender")
        print("=" * 60)
        print()
        print("Possible reasons:")
        print("  1. Blender is not running")
        print("  2. Blender addon is not installed or enabled")
        print("  3. Addon is not running on port 9876")
        print()
        print("To fix:")
        print("  1. Open Blender")
        print("  2. Install addon.py (Edit > Preferences > Add-ons > Install)")
        print("  3. Enable 'Blender MCP Server' addon")
        print("  4. Check the addon panel shows 'Server Running'")
        return False

    except socket.timeout:
        print("   ✗ Connection timeout!")
        print()
        print("=" * 60)
        print("✗ FAILED! Connection timeout")
        print("=" * 60)
        print()
        print("The connection timed out. Blender might be busy or not responding.")
        return False

    except Exception as e:
        print(f"   ✗ Error: {str(e)}")
        print()
        print("=" * 60)
        print(f"✗ FAILED! Unexpected error: {str(e)}")
        print("=" * 60)
        return False

    finally:
        try:
            sock.close()
        except:
            pass

if __name__ == "__main__":
    success = test_connection()
    sys.exit(0 if success else 1)
