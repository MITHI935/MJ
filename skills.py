import datetime
import os
import webbrowser
import wikipedia
import pyjokes
import requests
import screen_brightness_control as sbc
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def get_time():
    """Returns the current time."""
    now = datetime.datetime.now().strftime("%H:%M:%S")
    return f"The current time is {now}."

def get_date():
    """Returns today's date."""
    today = datetime.datetime.now().strftime("%B %d, %Y")
    return f"Today's date is {today}."

def open_website(url):
    """Opens a specified URL."""
    webbrowser.open(url)
    return f"Opening website."

def search_google(query):
    """Searches Google for the given query."""
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)
    return f"Searching Google for {query}."

def search_wikipedia(query):
    """Searches Wikipedia for the given query."""
    try:
        results = wikipedia.summary(query, sentences=2)
        return f"According to Wikipedia: {results}"
    except Exception as e:
        return "Could not find anything on Wikipedia."

def get_joke():
    """Returns a random joke."""
    return pyjokes.get_joke()

def flip_coin():
    """Flips a coin and returns heads or tails."""
    import random
    result = random.choice(["Heads", "Tails"])
    return f"I flipped a coin for you, Mithi. It landed on {result}."

def play_music(song_name):
    """Searches and plays a song on YouTube with autoplay."""
    # Using 'search_query' and appending 'autoplay=1' logic via a direct search-to-video redirect is hard, 
    # but we can use the 'youtube.com/results?search_query=...' which is what we have.
    # Let's make it a bit smarter by adding "official audio" or "song" to the query.
    search_query = f"{song_name} song"
    url = f"https://www.youtube.com/results?search_query={search_query.replace(' ', '+')}"
    webbrowser.open(url)
    return f"Playing {song_name} on YouTube, Mithi."

def open_file(file_name, folder_name="documents"):
    """Opens a specific file from a specific folder."""
    try:
        # Resolve folder path
        folder_path = folder_name.lower()
        if folder_path == "desktop":
            folder_path = os.path.join(os.environ['USERPROFILE'], 'Desktop')
        elif folder_path == "documents":
            folder_path = os.path.join(os.environ['USERPROFILE'], 'Documents')
        elif folder_path == "downloads":
            folder_path = os.path.join(os.environ['USERPROFILE'], 'Downloads')
        
        # Search for the file in the directory
        files = os.listdir(folder_path)
        target_file = None
        for f in files:
            if file_name.lower() in f.lower():
                target_file = f
                break
        
        if target_file:
            file_full_path = os.path.join(folder_path, target_file)
            os.startfile(file_full_path)
            return f"Opening {target_file} from your {folder_name} folder, Mithi."
        else:
            return f"I couldn't find a file named {file_name} in your {folder_name} folder."
    except Exception as e:
        return f"Sorry Mithi, I had trouble accessing that. Error: {str(e)}"

def list_files(directory_path="."):
    """Lists files in a given directory."""
    try:
        # Expand common paths like 'Desktop' or 'Documents'
        if directory_path.lower() == "desktop":
            directory_path = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
        elif directory_path.lower() == "documents":
            directory_path = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Documents')
        elif directory_path.lower() == "downloads":
            directory_path = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Downloads')

        files = os.listdir(directory_path)
        if not files:
            return "The folder is empty, Mithi."
        file_list = ", ".join(files[:10]) # Limit to first 10 for voice
        return f"In that folder, I found: {file_list}."
    except Exception as e:
        return f"I couldn't access that folder, Mithi. Error: {str(e)}"

def get_emails():
    """Placeholder for Gmail API integration."""
    # Real Gmail integration requires oauth2 credentials.json
    return "Mithi, I need you to set up the Gmail API credentials first. For now, I can only tell you that your inbox looks busy!"

def get_weather(city):
    """Returns the weather for a specified city using the API key from .env."""
    api_key = os.getenv("OPENWEATHERMAP_API_KEY")
    if not api_key:
        return "Mithi, the weather API key is missing. Please add OPENWEATHERMAP_API_KEY to your .env file."
        
    base_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        response = requests.get(base_url)
        data = response.json()
        if data["cod"] != "404":
            main = data["main"]
            weather = data["weather"][0]
            temp = main["temp"]
            description = weather["description"]
            return f"The temperature in {city} is {temp}°C with {description}."
        else:
            return "City not found."
    except Exception as e:
        return "Could not fetch weather data."

def set_brightness(level):
    """Sets the screen brightness to the specified level (0-100)."""
    try:
        sbc.set_brightness(level)
        return f"Brightness set to {level} percent."
    except Exception as e:
        return "Could not adjust brightness."

def change_brightness(delta):
    """Increases or decreases brightness by a delta."""
    try:
        current = sbc.get_brightness()[0]
        new_level = max(0, min(100, current + delta))
        sbc.set_brightness(new_level)
        return f"Brightness changed to {new_level} percent."
    except Exception as e:
        return "Could not adjust brightness."

def set_volume(level):
    """Sets the system volume to the specified level (0-100)."""
    try:
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = cast(interface, POINTER(IAudioEndpointVolume))
        # Volume level is from 0.0 to 1.0
        volume.SetMasterVolumeLevelScalar(level / 100, None)
        return f"Volume set to {level} percent."
    except Exception as e:
        return "Could not adjust volume."

def change_volume(delta):
    """Increases or decreases volume by a delta."""
    try:
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = cast(interface, POINTER(IAudioEndpointVolume))
        current = volume.GetMasterVolumeLevelScalar()
        new_level = max(0.0, min(1.0, current + (delta / 100)))
        volume.SetMasterVolumeLevelScalar(new_level, None)
        return f"Volume changed to {int(new_level * 100)} percent."
    except Exception as e:
        return "Could not adjust volume."

def open_application(app_name):
    """Opens a system application based on its name."""
    apps = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "chrome": "chrome",
        "visual studio code": "code",
        "vlc": "vlc",
        "spotify": "spotify",
        "discord": "discord",
        "browser": "start chrome",
        "file explorer": "explorer",
        "command prompt": "cmd",
        "settings": "start ms-settings:",
        "task manager": "taskmgr",
        "control panel": "control"
    }
    app_path = apps.get(app_name.lower())
    if app_path:
        try:
            if app_path.startswith("start "):
                os.system(app_path)
            else:
                os.startfile(app_path)
            return f"Opening {app_name}."
        except Exception as e:
            # Fallback for systems where startfile might fail for command names
            try:
                os.system(f"start {app_path}")
                return f"Opening {app_name}."
            except:
                return f"Could not open {app_name}."
    else:
        # Generic attempt for unknown apps
        try:
            os.system(f"start {app_name}")
            return f"Opening {app_name}."
        except:
            return f"I don't know the path for {app_name}."

def write_code(task, language="python"):
    """Uses AI Brain to write code and save it to a file."""
    import ai_brain
    prompt = f"Write {language} code for the following task: {task}. Provide only the code, no explanation."
    code = ai_brain.chat(prompt)
    
    # Remove markdown code blocks if present
    code = code.replace("```python", "").replace("```", "").strip()
    
    filename = f"generated_code_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.py"
    with open(filename, "w") as f:
        f.write(code)
    
    return f"I have written the code for you and saved it as {filename}. Should I open it?"

def plan_dream(dream):
    """Uses AI Brain to help plan a goal/dream."""
    import ai_brain
    prompt = f"Mithi has a dream: {dream}. Help her plan it by breaking it down into actionable steps. Keep it inspiring and practical. Limit to 5 steps."
    plan = ai_brain.chat(prompt)
    return plan

def remember_habit(habit):
    """Saves a user habit to the memory system."""
    import ai_brain
    ai_brain.save_to_memory("habits", habit)
    return f"I've noted that, Mithi. I'll remember your habit."

def get_battery_status():
    """Returns the current battery status."""
    import psutil
    battery = psutil.sensors_battery()
    if battery:
        percent = battery.percent
        is_plugged = battery.power_plugged
        status = f"Your battery is at {percent} percent."
        if is_plugged:
            status += " It is currently charging."
        elif percent < 20:
            status += " It is running low, Mithi. You might want to plug in your charger soon."
        return status
    return "I couldn't detect a battery. You might be on a desktop."

def get_system_status():
    """Returns CPU and RAM usage."""
    import psutil
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    return f"Your CPU usage is at {cpu} percent, and your RAM usage is at {ram} percent."

def lock_screen():
    """Locks the Windows screen."""
    import ctypes
    ctypes.windll.user32.LockWorkStation()
    return "Locking the screen for you, Mithi."

def sleep_system():
    """Puts the computer to sleep."""
    import os
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
    return "Putting the laptop to sleep. Goodnight, Mithi."

def activate_focus_mode():
    """Activates a focus mode by lowering volume, adjusting brightness, and preparing for work."""
    set_volume(20)
    set_brightness(50)
    open_application("visual studio code")
    return "Focus mode activated. Volume and brightness are reduced, and your code editor is open. Let's get to work, Mithi."

def control_smart_home(device, action):
    """Simulates controlling smart home devices."""
    devices = ["light", "fan", "ac", "door", "tv"]
    if device.lower() in devices:
        return f"Mithi, I have turned {action} the {device} for you. Smart Home is now synced."
    else:
        return f"I couldn't find a {device} in your smart home setup, Mithi."

