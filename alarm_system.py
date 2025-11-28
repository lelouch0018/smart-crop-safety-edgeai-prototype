import cv2
import numpy as np
import tensorflow as tf
from playsound import playsound
import threading
import time
import os

# --- CONFIGURATION ---
MODEL_PATH = "mobilenet_alarm.h5" # Make sure this matches your file name
ALARM_FILE = "siren.mp3"          # You need a sound file!
CONFIDENCE_THRESHOLD = 0.7        # 70% sure before screaming

# Load the trained model
print(f"Loading {MODEL_PATH}... (This might take a few seconds)")
try:
    model = tf.keras.models.load_model(MODEL_PATH)
    print("Model loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    exit()

# Alarm State Variables
last_alarm_time = 0
alarm_cooldown = 5 # Seconds between alarms

def play_alarm_sound():
    """Function to play sound in a separate thread so video doesn't freeze"""
    try:
        if os.path.exists(ALARM_FILE):
            playsound(ALARM_FILE)
        else:
            print("!!! ALARM TRIGGERED (But 'siren.mp3' not found) !!!")
    except Exception as e:
        print(f"Sound Error: {e}")

# Start Webcam
cap = cv2.VideoCapture(0) # 0 is usually the default webcam

if not cap.isOpened():
    print("Cannot open webcam!")
    exit()

print("System Armed. Press 'ESC' to quit.")

while True:
    ret, frame = cap.read()
    if not ret: break
    
    # 1. PREPROCESS IMAGE FOR MOBILENET
    # MobileNet expects 224x224 pixels
    resized_frame = cv2.resize(frame, (224, 224))
    
    # It expects pixel values between 0 and 1 (Normalization)
    img_array = resized_frame.astype('float32') / 255.0
    
    # It expects a "batch" of images, even if it's just one. 
    # Shape becomes (1, 224, 224, 3)
    img_array = np.expand_dims(img_array, axis=0)

    # 2. RUN INFERENCE (PREDICTION)
    # verbose=0 keeps the terminal clean
    prediction = model.predict(img_array, verbose=0)[0][0]
    
    # 3. INTERPRET RESULT
    # The model outputs a number between 0 and 1.
    # usually 0 = Class 0 (Safe) and 1 = Class 1 (Threat), OR vice versa.
    # The folders are sorted alphabetically by default in Keras flow_from_directory.
    # 'safe' comes before 'threat', so 0 = Safe, 1 = Threat.
    
    threat_probability = prediction 
    
    if threat_probability > CONFIDENCE_THRESHOLD:
        status = "!!! THREAT DETECTED !!!"
        color = (0, 0, 255) # Red
        
        # Trigger Alarm
        current_time = time.time()
        if current_time - last_alarm_time > alarm_cooldown:
            print(f"ALARM TRIGGERED! Score: {threat_probability:.2f}")
            threading.Thread(target=play_alarm_sound).start()
            last_alarm_time = current_time
            
    else:
        status = "SAFE"
        color = (0, 255, 0) # Green

    # 4. VISUALIZATION
    # Show the status text on the screen
    cv2.putText(frame, f"Status: {status}", (20, 50), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
    
    cv2.putText(frame, f"Threat Score: {threat_probability:.2f}", (20, 90), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

    cv2.imshow("Edge Threat Detection System", frame)

    # Press ESC to quit
    if cv2.waitKey(1) == 27: 
        break

cap.release()
cv2.destroyAllWindows()