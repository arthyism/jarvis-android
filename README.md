# jarvis-android
multimodal-ai  agent that can control android devices


Jarvis is a multimodal AI agent that acts as a pair of human hands and eyes for any Android device. Instead of relying on brittle DOM scraping, private APIs, or complex accessibility services, Omni-Touch navigates the mobile OS purely through computer vision and coordinate-based physical interactions. You give it a high-level natural language goal, and it visually processes the screen, decides the next logical action, and executes exact physical taps and swipes to achieve it.

The Problem It Solves:
Mobile operating systems are walled gardens. App A cannot talk to App B without complex, pre-approved API integrations. Traditional automation scripts break the second a UI updates or an unexpected pop-up appears. Omni-Touch bypasses the software layer entirely. By operating on the visual layer—literally "seeing" the pixels on the screen—it can seamlessly navigate across entirely different apps and handle unpredictable UI changes exactly like a human user would.


How It Works (The Architecture)
The agent operates in a continuous "See -> Think -> Act" loop, entirely hosted on Google Cloud and tethered via a local Python bridge.

The Visual Input (See): The local terminal runs a Python script utilizing the Android Debug Bridge (adb). It silently captures a raw frame buffer (screenshot) of the physical Android device in milliseconds.

Multimodal Reasoning (Think): The screenshot, along with the user's overarching goal (e.g., "Order an Uber to the address in my last text message"), is sent to the Gemini Multimodal API. Gemini acts as the visual brain, interpreting the UI elements, identifying the target app, and calculating the exact X/Y pixel coordinates of the necessary button.

Physical Execution (Act): Gemini returns a structured JSON payload containing the action type (tap, swipe, type) and the coordinates. The local script parses this and fires the corresponding adb shell input command. The physical phone registers a ghost tap, the UI updates, and the loop repeats until the goal is achieved.

