import audio_engine
import skills
import vision_engine
from ui_engine import mj_ui
import os
import random
import ai_brain

def get_agreeable_prefix():
    """Returns a random agreeable phrase in the current language."""
    import audio_engine
    if audio_engine.current_language == 'hi-in':
        prefixes = [
            "Ji Mithi, ",
            "Bilkul Mithi, ",
            "Zaroor Mithi, ",
            "Abhi karta hoon Mithi, ",
            "Haan Mithi, "
        ]
    else:
        prefixes = [
            "Yes, Mithi, ",
            "Certainly, Mithi. ",
            "Of course, Mithi, ",
            "Right away, Mithi. ",
            "Sure thing, Mithi, ",
            "Absolutely, Mithi. "
        ]
    return random.choice(prefixes)

def handle_gesture(gesture):
    """Callback for hand gestures."""
    import audio_engine
    if gesture == "stop":
        audio_engine.speak("Stopping current task, Mithi.")
    elif gesture == "sleep":
        audio_engine.speak("Going to sleep, Mithi.")
        # We need a way to signal the main loop to sleep
    elif gesture == "ok":
        audio_engine.speak("Acknowledged, Mithi.")

def run_mj():
    """Main execution loop for MJ."""
    # Start the MJ visual core
    mj_ui.start()
    
    audio_engine.speak("Hello, Mithi. MJ is online. Say 'Hey MJ' to wake me up.")
    
    is_awake = False
    
    while True:
        query = audio_engine.listen()

        if query == "none":
            continue

        if not is_awake:
            if 'hey mj' in query or 'hello mj' in query or 'hi mj' in query or 'wake up' in query:
                is_awake = True
                audio_engine.speak("Yes, Mithi. How can I help you?")
            continue

        if 'go to sleep' in query or 'stop listening' in query or 'so jao' in query:
            is_awake = False
            audio_engine.speak("I am going to sleep now, Mithi. Wake me up when you need me.")
            continue

        prefix = get_agreeable_prefix()

        # Time command
        if 'time' in query or 'समय' in query or 'वक़्त' in query:
            time_str = skills.get_time()
            if audio_engine.current_language == 'hi-in':
                # Simple translation for the response
                time_str = time_str.replace("The current time is", "Abhi ka samay hai")
            audio_engine.speak(prefix + time_str)

        # Date command
        elif 'date' in query or 'तारीख' in query or 'दिनांक' in query:
            date_str = skills.get_date()
            if audio_engine.current_language == 'hi-in':
                date_str = date_str.replace("Today's date is", "Aaj ki tareekh hai")
            audio_engine.speak(prefix + date_str)

        # Google search
        elif 'google search' in query or 'google' in query or 'गूगल' in query:
            prompt = "What should I search for on Google?"
            if audio_engine.current_language == 'hi-in':
                prompt = "Main Google par kya search karoon?"
            audio_engine.speak(prefix + prompt)
            
            search_query = audio_engine.listen()
            if search_query != "none":
                mj_ui.set_commanding(True)
                result = skills.search_google(search_query)
                mj_ui.set_commanding(False)
                res_msg = f"Done, Mithi. {result}"
                if audio_engine.current_language == 'hi-in':
                    res_msg = f"Ho gaya Mithi. Maine {search_query} ke liye search kar diya hai."
                audio_engine.speak(res_msg)

        # Wikipedia
        elif 'wikipedia' in query or 'विकिपीडिया' in query:
            prompt = "What should I search for on Wikipedia?"
            if audio_engine.current_language == 'hi-in':
                prompt = "Main Wikipedia par kya dhoondhoon?"
            audio_engine.speak(prefix + prompt)
            
            wiki_query = audio_engine.listen()
            if wiki_query != "none":
                mj_ui.set_commanding(True)
                result = skills.search_wikipedia(wiki_query)
                mj_ui.set_commanding(False)
                audio_engine.speak(result)

        # Music
        elif 'play music' in query or 'play song' in query or 'gaana bajao' in query or 'गाने' in query:
            # Check if user already specified the song
            song = query.replace('play music', '').replace('play song', '').replace('play', '').replace('gaana bajao', '').strip()
            if not song:
                prompt = "Which song would you like to hear, Mithi?"
                if audio_engine.current_language == 'hi-in':
                    prompt = "Aap kaun sa gaana sunna chahti hain, Mithi?"
                audio_engine.speak(prefix + prompt)
                song = audio_engine.listen()
            
            if song != "none":
                audio_engine.speak(prefix + skills.play_music(song))

        # Open specific file
        elif 'open file' in query or 'file kholo' in query:
            prompt = "Which file should I open, Mithi?"
            if audio_engine.current_language == 'hi-in':
                prompt = "Kaun si file kholoon, Mithi?"
            audio_engine.speak(prefix + prompt)
            file_name = audio_engine.listen()
            
            if file_name != "none":
                prompt = "In which folder is it located? Desktop, Documents, or Downloads?"
                if audio_engine.current_language == 'hi-in':
                    prompt = "Wo kaun se folder mein hai? Desktop, Documents, ya Downloads?"
                audio_engine.speak(prompt)
                folder_name = audio_engine.listen()
                
                if folder_name != "none":
                    audio_engine.speak(prefix + skills.open_file(file_name, folder_name))

        # File Manager / Folder
        elif 'file manager' in query or 'open folder' in query or 'dikhao' in query:
            prompt = "Which folder should I show you? Desktop, Documents, or Downloads?"
            if audio_engine.current_language == 'hi-in':
                prompt = "Main kaun sa folder dikhaoon?"
            audio_engine.speak(prefix + prompt)
            folder = audio_engine.listen()
            if folder != "none":
                audio_engine.speak(prefix + skills.list_files(folder))

        # Emails
        elif 'email' in query or 'message' in query or 'डाक' in query:
            audio_engine.speak(prefix + skills.get_emails())

        # Joke
        elif 'joke' in query or 'chutkula' in query or 'चुटकुला' in query or 'जोक' in query:
            joke = skills.get_joke()
            msg = prefix + "Here is a joke for you: " + joke
            if audio_engine.current_language == 'hi-in':
                msg = prefix + "Ek chutkula suniye: " + joke
            audio_engine.speak(msg)

        # Coin flip
        elif 'flip a coin' in query or 'toss a coin' in query or 'sikka uchalo' in query:
            msg = skills.flip_coin()
            if audio_engine.current_language == 'hi-in':
                msg = msg.replace("I flipped a coin for you, Mithi. It landed on", "Maine aapke liye sikka uchala hai, aur aaya hai")
            audio_engine.speak(prefix + msg)

        # Weather
        elif 'weather' in query or 'मौसम' in query:
            prompt = "Which city's weather would you like to know?"
            if audio_engine.current_language == 'hi-in':
                prompt = "Aap kis shehar ka mausam jaanna chahti hain?"
            audio_engine.speak(prefix + prompt)
            
            city = audio_engine.listen()
            if city != "none":
                result = skills.get_weather(city)
                audio_engine.speak(result)

        # Camera/Face detection
        elif 'detect unknown' in query or 'who is this' in query or 'security mode' in query:
            audio_engine.speak(prefix + "Activating security mode. Let me see who is there.")
            vision_engine.recognize_person()
            audio_engine.speak("Security scan complete.")

        elif 'open camera' in query or 'camera' in query or 'detect faces' in query or 'कैमरा' in query:
            msg = "Starting face detection now. Press 'q' to stop."
            if audio_engine.current_language == 'hi-in':
                msg = "Face detection shuru kar rahi hoon. Rokne ke liye 'q' dabayein."
            audio_engine.speak(prefix + msg)
            vision_engine.detect_faces()
            audio_engine.speak("Camera stopped, Mithi.")

        # Open apps/websites
        elif 'open youtube' in query or 'youtube' in query or 'यूट्यूब' in query:
            audio_engine.speak(prefix + skills.open_website("https://www.youtube.com"))

        elif 'open' in query or 'खोल' in query:
            # Handle both English "open X" and Hindi "X kholo"
            app_name = query.replace('open', '').replace('khola', '').replace('kholo', '').replace('खोलिए', '').replace('खोलें', '').replace('खोलो', '').strip()
            if app_name:
                audio_engine.speak(prefix + skills.open_application(app_name))
            else:
                prompt = "What should I open, Mithi?"
                if audio_engine.current_language == 'hi-in':
                    prompt = "Main kya kholoon, Mithi?"
                audio_engine.speak(prompt)
                app_query = audio_engine.listen()
                if app_query != "none":
                    audio_engine.speak(prefix + skills.open_application(app_query))

        # Smart Home
        elif 'turn on' in query or 'turn off' in query:
            action = "on" if "on" in query else "off"
            device = query.replace('turn on', '').replace('turn off', '').strip()
            if device:
                audio_engine.speak(prefix + skills.control_smart_home(device, action))
            else:
                audio_engine.speak("Which device should I control, Mithi?")

        # Avatar Mode
        elif 'show avatar' in query or '3d avatar' in query:
            mj_ui.toggle_hologram()
            audio_engine.speak(prefix + "Activating 3D Avatar mode. I am now in my holographic form, Mithi.")

        # Gesture Control
        elif 'extended gesture' in query or 'advance gesture' in query:
            msg = "Activating MJ Advanced Gesture Control. Palm to stop, Fist to sleep, Thumbs up for OK. Press 'q' to stop."
            if audio_engine.current_language == 'hi-in':
                msg = "Advanced gesture control shuru ho raha hai. Palm se rokiye, Fist se sulaiye. Rokne ke liye 'q' dabayein."
            audio_engine.speak(prefix + msg)
            vision_engine.gesture_control_extended(callback=handle_gesture)
            audio_engine.speak("Advanced gesture control deactivated.")

        elif 'gesture control' in query or 'hand control' in query or 'हाथ' in query:
            msg = "Activating MJ Hand Gesture Control. Use your thumb and index finger to change the volume. Press 'q' to stop."
            if audio_engine.current_language == 'hi-in':
                msg = "Gesture control shuru ho raha hai. Apne anguthe aur ungli se volume change karein. Rokne ke liye 'q' dabayein."
            audio_engine.speak(prefix + msg)
            vision_engine.gesture_volume_control()
            audio_engine.speak("Gesture control deactivated.")

        # Study Mode
        elif 'study mode' in query or 'padhai' in query or 'पढ़ाई' in query:
            msg = "Activating Study Mode. I will alert you if I see your phone. Press 'q' to stop."
            if audio_engine.current_language == 'hi-in':
                msg = "Study mode shuru ho raha hai. Agar aap phone use karengi toh main aapko alert karoongi. Rokne ke liye 'q' dabayein."
            audio_engine.speak(prefix + msg)
            vision_engine.smart_study_mode(callback=audio_engine.speak)
            audio_engine.speak("Study mode deactivated.")

        # Emotion Detection
        elif 'emotion' in query or 'how am i feeling' in query or 'mood' in query:
            msg = "Let me check your mood, Mithi. Look at the camera."
            if audio_engine.current_language == 'hi-in':
                msg = "Main aapka mood check karti hoon Mithi. Camera ki taraf dekhiye."
            audio_engine.speak(prefix + msg)
            vision_engine.detect_emotion()
            audio_engine.speak("Emotion detection finished.")

        # Smart Laptop Automation
        elif 'battery' in query:
            audio_engine.speak(prefix + skills.get_battery_status())

        elif 'system status' in query or 'cpu usage' in query or 'ram usage' in query:
            audio_engine.speak(prefix + skills.get_system_status())

        elif 'lock screen' in query or 'lock laptop' in query:
            audio_engine.speak(prefix + skills.lock_screen())

        elif 'sleep laptop' in query or 'sleep pc' in query or 'sleep system' in query:
            audio_engine.speak(prefix + skills.sleep_system())

        elif 'focus mode' in query or 'work mode' in query:
            audio_engine.speak(prefix + skills.activate_focus_mode())

        # Settings
        elif 'set brightness' in query or 'ब्राइटनेस' in query:
            try:
                numbers = [int(s) for s in query.split() if s.isdigit()]
                if numbers:
                    level = numbers[0]
                    audio_engine.speak(prefix + skills.set_brightness(level))
                else:
                    audio_engine.speak("What level should I set?")
            except:
                audio_engine.speak("I'm sorry, Mithi.")

        elif 'increase brightness' in query or 'brightness badhao' in query:
            audio_engine.speak(prefix + skills.change_brightness(10))

        elif 'decrease brightness' in query or 'brightness kam karo' in query:
            audio_engine.speak(prefix + skills.change_brightness(-10))

        elif 'set volume' in query or 'आवाज़' in query:
            try:
                numbers = [int(s) for s in query.split() if s.isdigit()]
                if numbers:
                    level = numbers[0]
                    audio_engine.speak(prefix + skills.set_volume(level))
                else:
                    audio_engine.speak("What volume level?")
            except:
                audio_engine.speak("I'm sorry, Mithi.")

        elif 'increase volume' in query or 'volume badhao' in query or 'awaaz badhao' in query:
            audio_engine.speak(prefix + skills.change_volume(10))

        elif 'decrease volume' in query or 'volume kam karo' in query or 'awaaz kam karo' in query:
            audio_engine.speak(prefix + skills.change_volume(-10))

        # New Features
        elif 'hologram mode' in query or 'hologram' in query:
            mj_ui.toggle_hologram()
            msg = "Hologram mode toggled, Mithi."
            if audio_engine.current_language == 'hi-in':
                msg = "Hologram mode on ho gaya hai Mithi."
            audio_engine.speak(prefix + msg)

        elif 'write code' in query or 'coding' in query or 'code likho' in query:
            prompt = "What should the code do, Mithi?"
            if audio_engine.current_language == 'hi-in':
                prompt = "Code kya karna chahiye, Mithi?"
            audio_engine.speak(prefix + prompt)
            task = audio_engine.listen()
            if task != "none":
                audio_engine.speak(prefix + skills.write_code(task))

        elif 'remember' in query or 'yaad rakho' in query:
            habit = query.replace('remember', '').replace('yaad rakho', '').strip()
            if not habit:
                prompt = "What should I remember, Mithi?"
                if audio_engine.current_language == 'hi-in':
                    prompt = "Mujhe kya yaad rakhna chahiye?"
                audio_engine.speak(prefix + prompt)
                habit = audio_engine.listen()
            
            if habit != "none":
                audio_engine.speak(prefix + skills.remember_habit(habit))

        elif 'dream planner' in query or 'plan my dream' in query or 'sapna' in query:
            prompt = "Tell me about your dream or goal, Mithi."
            if audio_engine.current_language == 'hi-in':
                prompt = "Mujhe apne sapne ya goal ke baare mein bataiye."
            audio_engine.speak(prefix + prompt)
            dream = audio_engine.listen()
            if dream != "none":
                audio_engine.speak(prefix + skills.plan_dream(dream))

        # Voice switching
        elif 'female voice' in query or 'mahila awaaz' in query or 'महिला आवाज़' in query:
            voices = audio_engine.get_voices()
            target_index = -1
            for i, name in enumerate(voices):
                if "female" in name.lower() or "zira" in name.lower():
                    target_index = i
                    break
            
            if target_index != -1 and audio_engine.set_voice(target_index):
                msg = "I have switched to the female voice."
                if audio_engine.current_language == 'hi-in':
                    msg = "Maine mahila awaaz chun li hai."
                audio_engine.speak(prefix + msg)

        elif 'male voice' in query or 'purush awaaz' in query or 'पुरुष आवाज़' in query:
            voices = audio_engine.get_voices()
            target_index = -1
            for i, name in enumerate(voices):
                if "male" in name.lower() or "david" in name.lower():
                    target_index = i
                    break
            
            if target_index != -1 and audio_engine.set_voice(target_index):
                msg = "I have switched to the male voice."
                if audio_engine.current_language == 'hi-in':
                    msg = "Maine purush awaaz chun li hai."
                audio_engine.speak(prefix + msg)

        # Language switching
        elif 'hindi language' in query or 'hindi mein baat karo' in query or 'हिंदी' in query:
            if audio_engine.set_language('hi-in'):
                audio_engine.speak("Theek hai Mithi, ab main Hindi mein baat karoongi.")
            else:
                audio_engine.speak("I'm sorry, Mithi, I couldn't switch to Hindi.")

        elif 'english language' in query or 'speak in english' in query or 'अंग्रेजी' in query:
            if audio_engine.set_language('en-in'):
                audio_engine.speak("Of course, Mithi, I have switched back to English.")
            else:
                audio_engine.speak("I'm sorry, Mithi, I couldn't switch to English.")

        # Shutdown
        elif 'shutdown' in query or 'stop' in query or 'quit' in query or 'बंद करो' in query:
            msg = "Shutting down now. Goodbye, Mithi! Have a wonderful day!"
            if audio_engine.current_language == 'hi-in':
                msg = "Ab main jaa rahi hoon. Alvida Mithi! Aapka din shubh ho!"
            audio_engine.speak(msg)
            break

        else:
            # Fallback to AI Brain for natural conversation
            print(f"Routing to AI Brain: {query}")
            response = ai_brain.chat(query, language=audio_engine.current_language)
            audio_engine.speak(response)

if __name__ == "__main__":
    run_mj()
