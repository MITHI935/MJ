# MJ - AI Assistant

MJ is a sophisticated, voice-activated AI assistant designed to help with productivity, system control, and visual tasks. It supports both English and Hindi, making it a versatile companion for daily activities.

## 🌟 Features

### 🎙️ Voice Control & NLP
- **Multi-language Support**: Seamlessly switch between English and Hindi.
- **Natural Interaction**: Responds with agreeable prefixes and personalized messages (tailored for Mithi).
- **Voice Customization**: Choose between male and female system voices.

### 🛠️ Core Skills
- **Time & Date**: Quick access to current time and date.
- **Web Search**: Integration with Google Search and Wikipedia.
- **Weather**: Real-time weather updates for any city (requires OpenWeatherMap API key).
- **Entertainment**: Built-in joke generator to lighten the mood.
- **App Launcher**: Open system applications like Notepad, Calculator, Chrome, and more.

### 👁️ Vision Capabilities
- **Face Detection**: Real-time face tracking using OpenCV.
- **Gesture Volume Control**: Adjust system volume using hand gestures (thumb and index finger distance).
- **Smart Study Mode**: Powered by YOLOv8, it detects when you are using your phone and sends a friendly reminder to stay focused.
- **Emotion Detection**: Uses DeepFace to analyze and identify your current mood.

### 💻 System Control
- **Brightness & Volume**: Voice-controlled system settings adjustment.
- **UI Overlay**: A dedicated visual interface for the assistant.

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- A working microphone and camera.
- **Windows OS** (optimized for Windows system controls like volume and brightness).

### Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd "MY MJ"
    ```

2.  **Install dependencies**:
    You can use the provided installation script or pip directly:
    ```bash
    python install_deps.py
    ```
    *Or manually:*
    ```bash
    pip install -r requirements.txt
    ```
    *Note: You may need to install `pyaudio` manually if the pip install fails. For Windows, use the appropriate `.whl` file if necessary.*

3.  **Setup API Keys**:
    Create a `.env` file in the root directory (you can use `.env.example` as a template). Add your API keys there:
    ```env
    GEMINI_API_KEY=your_gemini_api_key
    OPENWEATHERMAP_API_KEY=your_openweathermap_api_key
    ```
    - Get your Gemini API key from [Google AI Studio](https://aistudio.google.com/).
    - Get your OpenWeatherMap API key from [OpenWeatherMap](https://openweathermap.org/api).

### Running the Assistant

To start MJ, run the main script:

```bash
python main.py
```

## interacting with MJ

You can use commands like:
- *"What is the time?"* or *"Samay kya hai?"*
- *"Open YouTube"*
- *"Search Google for Python tutorials"*
- *"Tell me a joke"*
- *"How is the weather in Delhi?"*
- *"Activate Study Mode"*
- *"Set volume to 50"*
- *"Switch to Hindi"*

## 📂 Project Structure

- `main.py`: The central execution loop and command handler.
- `audio_engine.py`: Handles speech-to-text and text-to-speech.
- `vision_engine.py`: Contains all computer vision logic (YOLO, MediaPipe, OpenCV).
- `skills.py`: Implementation of various utility functions and API integrations.
- `ui_engine.py`: Manages the visual interface.
- `requirements.txt`: List of necessary Python libraries.

## 🛡️ License
This project is for personal use and educational purposes.
