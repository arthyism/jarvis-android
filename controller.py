import os
import json
from PIL import Image
from google import genai
from google.genai import types

# Initialize the client (it automatically picks up the GEMINI_API_KEY from your env)
client = genai.Client()

def get_agent_action(image_path, goal):
    print(f"🧠 Thinking about how to: '{goal}'...")
    
    # Load your mock screenshot
    img = Image.open('/Users/kartik/Development/jarvis-android/sample_screenshot.JPG')
    print("here-1")
    prompt = f"""
    You are an autonomous Android UI navigation agent. 
    You are looking at a screenshot of a smartphone. 
    The user's goal is: "{goal}"
    
    Determine the EXACT single next action to take to progress toward this goal.
    You must return a JSON object with the following structure:
    {{
        "action": "tap" | "type" | "swipe" | "done",
        "x": <pixel_x_coordinate_integer>,
        "y": <pixel_y_coordinate_integer>,
        "text": "<text to type if action is 'type', otherwise empty string>",
        "reasoning": "<brief 1-sentence explanation of why you chose this action>"
    }}
    
    If you need to tap a button, estimate the center X and Y pixel coordinates visually. 
    Assume a standard mobile resolution (e.g., 1080x2400) if you need a reference, but rely strictly on the visual layout to find the target.
    """
    
    # We use gemini-2.5-pro for the best multimodal reasoning on complex UIs
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=[img, prompt],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.1, # Keep it deterministic and strict
        ),
    )
    
    return json.loads(response.text)

if __name__ == "__main__":

    
    goal = "Tap the search icon at the top of the screen."
    
    try:
        action = get_agent_action("mock_screen.png", goal)
        print("\n🤖 Agent Decision Payload:")
        print(json.dumps(action, indent=2))
        
        # Later, your ADB script will read this JSON and run: 
        # adb shell input {action['action']} {action['x']} {action['y']}
        
    except FileNotFoundError:
        print("❌ Please save a dummy screenshot as 'mock_screen.png' in this directory first!")