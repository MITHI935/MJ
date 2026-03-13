import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

MEMORY_FILE = "mj_memory.json"

def load_memory():
    """Loads memory from a JSON file."""
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return {"habits": [], "preferences": {}, "goals": []}

def save_to_memory(category, item):
    """Saves an item to a specific memory category."""
    memory = load_memory()
    if category in memory:
        if isinstance(memory[category], list):
            if item not in memory[category]:
                memory[category].append(item)
        else:
            memory[category] = item
    else:
        memory[category] = [item]
    
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)

# Configure the API key
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)
else:
    print("Warning: GEMINI_API_KEY not found in environment variables.")

# Initialize the model and a chat session to maintain context
try:
    # Using gemini-flash-latest which is verified to work
    model = genai.GenerativeModel('gemini-flash-latest')
    chat_session = model.start_chat(history=[])
except Exception as e:
    model = None
    chat_session = None
    print(f"Error initializing AI Brain: {e}")

def chat(query, language='en-in'):
    """Sends a query to the AI and returns the response."""
    if not api_key or not chat_session:
        if language == 'hi-in':
            return "Maaf kijiye Mithi, mera AI brain abhi connect nahi ho pa raha hai. Kripya apna Gemini API key check karein."
        return "I'm sorry, Mithi, my AI brain is currently disconnected. Please check your Gemini API key."

    memory = load_memory()
    memory_context = f"Here is some context about Mithi: Habits: {', '.join(memory['habits']) if memory['habits'] else 'None yet'}. Preferences: {memory['preferences']}. Goals: {', '.join(memory['goals']) if memory['goals'] else 'None yet'}."

    # Define the persona based on the language
    system_prompt = (
        "You are MJ, an advanced, highly intelligent, and loyal AI assistant created to serve your boss, Mithi. "
        "You are conversational, empathetic, and slightly witty, but always deeply respectful and agreeable to Mithi. "
        "You speak naturally like a human companion. Keep your responses concise (1-3 sentences) because they will be spoken out loud via Text-to-Speech. "
        f"{memory_context}"
    )
    
    if language == 'hi-in':
        system_prompt += (
            "You MUST respond in Hindi (written in Roman script or Devanagari, but preferably easy to read for a TTS engine, so natural conversational Hindi). "
            "Address your boss affectionately but respectfully as 'Mithi'. "
            "Example: 'Haan Mithi, main samajh raha hoon. Aap bilkul fikar mat kijiye.'"
        )
    else:
        system_prompt += (
            "You MUST respond in English. "
            "Address your boss respectfully as 'Mithi'. "
            "Example: 'Of course, Mithi. I completely understand what you mean.'"
        )

    # Prepend the system prompt invisibly to guide the model's response for this specific turn
    full_prompt = f"{system_prompt}\n\nMithi says: {query}"

    try:
        response = chat_session.send_message(full_prompt)
        # Clean up any potential markdown formatting as this is for TTS
        text = response.text.replace('*', '').replace('#', '').strip()
        return text
    except Exception as e:
        print(f"AI Brain error: {e}")
        if language == 'hi-in':
            return "Mithi, mujhe abhi sochne mein thodi dikkat ho rahi hai."
        return "I'm having a little trouble thinking right now, Mithi."
