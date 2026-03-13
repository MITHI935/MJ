import subprocess
import sys

def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

packages = [
    "SpeechRecognition",
    "pyttsx3",
    "opencv-python",
    "wikipedia",
    "pyjokes",
    "requests",
    "screen-brightness-control",
    "pycaw",
    "comtypes",
    "gtts",
    "pygame",
    "pyaudio"
]

if __name__ == "__main__":
    for pkg in packages:
        try:
            print(f"Attempting to install {pkg}...")
            install(pkg)
            print(f"Successfully installed {pkg}")
        except Exception as e:
            print(f"Failed to install {pkg}: {e}")
