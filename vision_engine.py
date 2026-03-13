import cv2
import math
import numpy as np
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from ultralytics import YOLO
from deepface import DeepFace
import time
import os

def detect_faces():
    """Starts a camera and detects faces using OpenCV Haar Cascades."""
    # Use the verified path for Haar Cascade
    cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(cascade_path)
    
    if face_cascade.empty():
        print("❌ Error: Could not load Haar Cascade XML.")
        return

    cap = cv2.VideoCapture(0)
    print("Opening camera for Face Detection... Press 'q' to quit.")
    
    while True:
        ret, frame = cap.read()
        if not ret: break
        
        # Convert to grayscale for Haar Cascade
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces (Adjusted for better sensitivity: scaleFactor 1.1, minNeighbors 3)
        faces = face_cascade.detectMultiScale(gray, 1.1, 3, minSize=(30, 30))
        
        for (x, y, w, h) in faces:
            # Draw rectangle around face
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, "Face Detected", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
        
        cv2.imshow('MJ Face Detection', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break
        
    cap.release()
    cv2.destroyAllWindows()

def gesture_volume_control():
    """Controls system volume using hand gestures. Falling back to OpenCV if MediaPipe fails."""
    try:
        import mediapipe as mp
        # Check if solutions is available, if not, this will raise AttributeError
        mp_hands = mp.solutions.hands
        hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
        mp_draw = mp.solutions.drawing_utils
        
        cap = cv2.VideoCapture(0)
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = cast(interface, POINTER(IAudioEndpointVolume))
        vol_range = volume.GetVolumeRange()
        min_vol, max_vol = vol_range[0], vol_range[1]

        while True:
            success, img = cap.read()
            if not success: break
            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            results = hands.process(img_rgb)
            if results.multi_hand_landmarks:
                for hand_lms in results.multi_hand_landmarks:
                    lm_list = []
                    for id, lm in enumerate(hand_lms.landmark):
                        h, w, c = img.shape
                        cx, cy = int(lm.x * w), int(lm.y * h)
                        lm_list.append([id, cx, cy])
                    if len(lm_list) != 0:
                        x1, y1 = lm_list[4][1], lm_list[4][2]
                        x2, y2 = lm_list[8][1], lm_list[8][2]
                        cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
                        cv2.circle(img, (x1, y1), 10, (255, 0, 255), cv2.FILLED)
                        cv2.circle(img, (x2, y2), 10, (255, 0, 255), cv2.FILLED)
                        cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), 3)
                        length = math.hypot(x2 - x1, y2 - y1)
                        vol = np.interp(length, [30, 250], [min_vol, max_vol])
                        volume.SetMasterVolumeLevel(vol, None)
                        vol_perc = np.interp(length, [30, 250], [0, 100])
                        cv2.putText(img, f'Volume: {int(vol_perc)} %', (40, 50), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 3)
                    mp_draw.draw_landmarks(img, hand_lms, mp_hands.HAND_CONNECTIONS)
            cv2.imshow("MJ Gesture Controller", img)
            if cv2.waitKey(1) & 0xFF == ord('q'): break
        cap.release()
        cv2.destroyAllWindows()
    except Exception as e:
        print(f"❌ MediaPipe failed: {e}. Gesture control is currently unavailable.")

def smart_study_mode(callback=None):
    """Detects phones and alerts the user (Study Mode)."""
    model = YOLO("yolov8n.pt") # Small and fast model
    cap = cv2.VideoCapture(0)
    print("Study Mode Active. Press 'q' to quit.")
    
    last_alert_time = 0
    
    while True:
        ret, frame = cap.read()
        if not ret: break
        
        results = model(frame, verbose=False)
        phone_detected = False
        
        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                label = model.names[cls]
                if label == "cell phone":
                    phone_detected = True
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 3)
                    cv2.putText(frame, "PHONE DETECTED!", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        
        if phone_detected and (time.time() - last_alert_time > 5):
            if callback:
                callback("Mithi, please put your phone away and focus on your studies!")
            last_alert_time = time.time()

        cv2.imshow('MJ Study Mode', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break
    cap.release()
    cv2.destroyAllWindows()

def recognize_person():
    """Detects and recognizes if the person is Mithi or Unknown."""
    cap = cv2.VideoCapture(0)
    print("Starting Recognition... Press 'q' to quit.")
    
    # Path to your known face image
    known_face_path = "mithi.jpg"
    
    while True:
        ret, frame = cap.read()
        if not ret: break
        
        try:
            if os.path.exists(known_face_path):
                # Compare detected face with mithi.jpg
                results = DeepFace.verify(frame, known_face_path, enforce_detection=False)
                if results['verified']:
                    label = "BOSS: MITHI"
                    color = (0, 255, 0)
                else:
                    label = "WARNING: UNKNOWN PERSON"
                    color = (0, 0, 255)
            else:
                label = "NO FACE DATA (Save mithi.jpg)"
                color = (255, 255, 0)
                
            cv2.putText(frame, label, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
        except Exception as e:
            pass

        cv2.imshow('MJ Security - Face Recognition', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break
    cap.release()
    cv2.destroyAllWindows()

def gesture_control_extended(callback=None):
    """Placeholder for extended gestures if MediaPipe is unavailable."""
    print("❌ Gesture Control Extended requires MediaPipe.")
    if callback: callback("stop")

def detect_emotion():
    """Detects the user's emotion."""
    cap = cv2.VideoCapture(0)
    print("Detecting Emotion... Press 'q' to quit.")
    
    while True:
        ret, frame = cap.read()
        if not ret: break
        
        try:
            results = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
            emotion = results[0]['dominant_emotion']
            cv2.putText(frame, f"Emotion: {emotion}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        except Exception as e:
            pass

        cv2.imshow('MJ Emotion Detection', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    detect_faces()
