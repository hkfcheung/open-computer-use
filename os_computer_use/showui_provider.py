# os_computer_use/showui_provider.py - Updated with call method
import os
import requests
import base64
from PIL import Image
import json

class ShowUIProvider:
    def __init__(self):
        self.base_url = os.getenv("SHOWUI_URL", "http://localhost:5000")
        self.name = "ShowUI (Local Fine-tuned)"
        print(f"ShowUIProvider initialized with URL: {self.base_url}")
        
        # Test connection
        try:
            response = requests.get(f"{self.base_url}/health", timeout=2)
            if response.status_code == 200:
                print(f"✅ Connected to local ShowUI at {self.base_url}")
            else:
                print(f"⚠️ ShowUI backend returned status: {response.status_code}")
        except Exception as e:
            print(f"❌ Could not connect to ShowUI backend at {self.base_url}")
            print(f"   Error: {e}")
    
    def call(self, query, screenshot_path):
        """Main method called by the agent - returns (x, y) tuple in PIXELS"""
        print(f"\n🎯 ShowUI.call: Looking for '{query}' in {screenshot_path}")
        
        try:
            # Check if screenshot exists
            if not os.path.exists(screenshot_path):
                print(f"❌ Screenshot not found: {screenshot_path}")
                # Return center of screen as fallback
                return (960, 540)  # Default 1920x1080 center
            
            # Send request to backend
            response = requests.post(
                f"{self.base_url}/click",
                json={
                    "screenshot_path": screenshot_path,
                    "query": query
                },
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get('success'):
                    # IMPORTANT: Get PIXEL coordinates, not normalized!
                    x_pixel = result.get('x_pixel')
                    y_pixel = result.get('y_pixel')
                    
                    # If pixel coordinates not provided, calculate from normalized
                    if x_pixel is None or y_pixel is None:
                        coords = result.get('coordinates', [0.5, 0.5])
                        # Get image dimensions to convert to pixels
                        img = Image.open(screenshot_path)
                        x_pixel = int(coords[0] * img.width)
                        y_pixel = int(coords[1] * img.height)
                    
                    print(f"✅ Found '{query}' at pixels: ({x_pixel}, {y_pixel})")
                    return (x_pixel, y_pixel)  # Return tuple of integers
                else:
                    print(f"❌ Element not found: {query}")
                    # Return center of image as fallback
                    try:
                        img = Image.open(screenshot_path)
                        return (img.width // 2, img.height // 2)
                    except:
                        return (960, 540)
            else:
                print(f"❌ Request failed: {response.status_code}")
                print(f"   Response: {response.text}")
                return (960, 540)
                
        except Exception as e:
            print(f"❌ ShowUI Error: {e}")
            import traceback
            traceback.print_exc()
            return (960, 540)  # Default fallback
    
    def click(self, query, screenshot_path):
        """Handle click requests - NOTE THE PARAMETER ORDER!"""
        # The computer use system calls this as: showui.click(screenshot_path, query)
        # But we expect: click(query, screenshot_path)
        # So we need to detect and swap if needed
        
        # Check if first param looks like a file path
        if isinstance(query, str) and (query.endswith('.png') or query.startswith('C:\\') or query.startswith('/')):
            # Parameters are swapped - fix them
            screenshot_path, query = query, screenshot_path
            print(f"\n🔄 Swapped parameters - detected reversed order")
        
        # Use the call method
        return self.call(query, screenshot_path)
    
    def __call__(self, *args):
        """Make provider callable with flexible parameter order"""
        if len(args) == 2:
            # Detect which parameter is which
            arg1, arg2 = args
            
            # If first arg looks like a file path, swap them
            if isinstance(arg1, str) and (arg1.endswith('.png') or arg1.startswith('C:\\') or arg1.startswith('/')):
                return self.call(arg2, arg1)  # query, screenshot_path
            else:
                return self.call(arg1, arg2)  # query, screenshot_path
        else:
            raise ValueError(f"Expected 2 arguments, got {len(args)}")