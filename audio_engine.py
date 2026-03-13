import pyttsx3
import speech_recognition as sr
from ui_engine import mj_ui
from gtts import gTTS
import os
import pygame

# Initialize the text-to-speech engine for English
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')

# Initial language configuration
current_language = 'en-in' # English (India)
tts_engine = 'pyttsx3' # Default engine for English

def _set_initial_voice():
    """Sets the initial voice to female if available."""
    for i, v in enumerate(voices):
        if "zira" in v.name.lower() or "female" in v.name.lower():
            engine.setProperty('voice', v.id)
            return i
    if voices:
        engine.setProperty('voice', voices[0].id)
    return 0

current_voice_index = _set_initial_voice()
engine.setProperty('rate', 170)

# Initialize pygame mixer for gTTS audio
pygame.mixer.init()

def get_voices():
    """Returns a list of available voice names."""
    return [v.name for v in voices]

def set_voice(voice_index):
    """Sets the voice by its index."""
    global current_voice_index, tts_engine
    if 0 <= voice_index < len(voices):
        engine.setProperty('voice', voices[voice_index].id)
        current_voice_index = voice_index
        tts_engine = 'pyttsx3'
        return True
    return False

def set_language(lang_code):
    """Sets the recognition and TTS language."""
    global current_language, tts_engine
    if lang_code == 'hi-in':
        current_language = 'hi-in'
        tts_engine = 'gtts'
        return True
    elif lang_code == 'en-in':
        current_language = 'en-in'
        tts_engine = 'pyttsx3'
        return True
    return False

def speak(text):
    """Makes MJ speak in the selected language and shows 'Crazy' animation."""
    mj_ui.set_listening(False)
    mj_ui.set_commanding(True) # Start crazy animation while MJ speaks
    print(f"MJ: {text}")
    
    if tts_engine == 'gtts':
        try:
            tts = gTTS(text=text, lang='hi')
            filename = "temp_audio.mp3"
            tts.save(filename)
            
            pygame.mixer.music.load(filename)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
            
            pygame.mixer.music.unload()
            os.remove(filename)
        except Exception as e:
            print(f"Error in Hindi TTS: {e}")
            # Fallback to English engine if gTTS fails
            engine.say(text)
            engine.runAndWait()
    else:
        engine.say(text)
        engine.runAndWait()
    
    mj_ui.set_commanding(False) # Stop crazy animation after speaking

def listen():
    """Listens for user input in the current language."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print(f"Listening ({current_language})...")
        mj_ui.set_listening(True)
        # Faster adjustment for ambient noise
        recognizer.adjust_for_ambient_noise(source, duration=0.3)
        recognizer.pause_threshold = 0.8 # Slightly faster pause detection
        try:
            # Set a timeout so it doesn't wait forever if no one speaks
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=5)
        except sr.WaitTimeoutError:
            mj_ui.set_listening(False)
            return "none"

    try:
        print("Recognizing...")
        mj_ui.set_listening(False)
        query = recognizer.recognize_google(audio, language=current_language)
        print(f"User: {query}")
        return query.lower()
    except Exception as e:
        mj_ui.set_listening(False)
        # print(f"Recognition error: {e}")
        return "none"
