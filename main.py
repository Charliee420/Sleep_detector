import cv2
import pygame
import os
import time

# Initialize sound
try:
    pygame.mixer.init()
except Exception as e:
    print(f"Error initializing pygame mixer: {e}")

SOUND_FILE = "alaram_sound.mp3"

def check_sound_file():
    return os.path.exists(SOUND_FILE)

# Load Haar Cascades from cv2 data
# These XML files are included with opencv-python
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
# Eyeglasses cascade for better detection if user wears glasses
glasses_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye_tree_eyeglasses.xml')

print("Starting Sleep Detector (Haar Cascade method)...")
print("Press 'q' to quit.")

cap = cv2.VideoCapture(0)

cv2.namedWindow('Sleep Detector', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Sleep Detector', 800, 600)

score = 0
alarm_on = False
THRESHOLD = 15  # Sensitivity: Higher = takes longer to trigger alarm (approx 0.5-1 sec at 30fps)

while True:
    ret, frame = cap.read()
    if not ret:
        continue
        
    frame = cv2.flip(frame, 1)
    height, width = frame.shape[:2]
    
    # Convert to grayscale for detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Detect faces
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5, minSize=(30, 30))
    
    face_detected = False
    eyes_detected = False
    
    # Draw black info bar at bottom
    cv2.rectangle(frame, (0, height-40), (width, height), (0,0,0), -1)
    
    for (x, y, w, h) in faces:
        face_detected = True
        cv2.rectangle(frame, (x, y), (x+w, y+h), (100, 100, 100), 1)
        
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]
        
        # Try detecting eyes
        eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=10, minSize=(15, 15))
        
        # If no eyes, try glasses cascade
        if len(eyes) == 0:
            eyes = glasses_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=10, minSize=(15, 15))
            
        if len(eyes) > 0:
            eyes_detected = True
            for (ex, ey, ew, eh) in eyes:
                cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)
    
    # Logic Update
    if face_detected:
        if not eyes_detected:
            # Face found but no eyes -> Likely Closed
            score += 1
            cv2.putText(frame, "Stat: CLOSED", (10, height-10), 
                        cv2.FONT_HERSHEY_COMPLEX_SMALL, 1, (0, 0, 255), 1, cv2.LINE_AA)
        else:
            # Eyes found -> Open
            score -= 2 # Reduce score faster when open
            if score < 0: score = 0
            cv2.putText(frame, "Stat: OPEN", (10, height-10), 
                        cv2.FONT_HERSHEY_COMPLEX_SMALL, 1, (0, 255, 0), 1, cv2.LINE_AA)
    else:
        # No face -> Reset or reduce
        score -= 1
        if score < 0: score = 0
        cv2.putText(frame, "Stat: NO FACE", (10, height-10), 
                    cv2.FONT_HERSHEY_COMPLEX_SMALL, 1, (200, 200, 200), 1, cv2.LINE_AA)
    
    # Display Score
    cv2.putText(frame, f'Drowsy Score: {score}', (width-200, height-10), 
                cv2.FONT_HERSHEY_COMPLEX_SMALL, 1, (255, 255, 255), 1, cv2.LINE_AA)
    
    # Check Alarm
    if score > THRESHOLD:
        cv2.putText(frame, "WAKE UP!", (width//2 - 100, height//2), 
                    cv2.FONT_HERSHEY_PLAIN, 4, (0, 0, 255), 4)
        
        if not alarm_on:
            if check_sound_file():
                try:
                    pygame.mixer.music.load(SOUND_FILE)
                    pygame.mixer.music.play(-1)
                    alarm_on = True
                except Exception as e:
                    print(f"Sound error: {e}")
            else:
                # Fallback to system beep if no file found (Windows only)
                try:
                    import winsound
                    winsound.Beep(2500, 100) # Frequency 2500Hz, 100ms (blocking but short)
                except ImportError:
                    pass
                
                cv2.putText(frame, "Sound Missing! (Beeping)", (width//2 - 120, height//2 + 50), 
                            cv2.FONT_HERSHEY_PLAIN, 1, (0, 255, 255), 2)
    else:
        if alarm_on:
            pygame.mixer.music.stop()
            alarm_on = False

    cv2.imshow('Sleep Detector', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
        
cap.release()
cv2.destroyAllWindows()
pygame.mixer.quit()
