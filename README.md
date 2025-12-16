# Sleep Detector 😴🚨

A real-time driver drowsiness detection system built with Python and OpenCV. This application monitors your eyes using your webcam and triggers a loud alarm if it detects you are falling asleep.

## Features
- **Real-time Face & Eye Detection**: Uses OpenCV's robust Haar Cascade classifiers.
- **Drowsiness Logic**: Intelligently tracks eye status over time to prevent false alarms from blinking.
- **Audio Alarm**: Plays a custom sound (`alaram_sound.mp3`) when sleep is detected.
- **Visual Feedback**: Displays status (OPEN/CLOSED) and a "Drowsy Score" on the screen.
- **Fallback Alert**: Uses system beeping if the audio file is missing (Windows only).

## Prerequisites
- Python 3.x
- A working webcam

## Installation

1. **Clone or Download** this repository.
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   *Dependencies include: `opencv-python`, `pygame`, `numpy`.*

## Usage

1. **Run the application**:
   ```bash
   python main.py
   ```
2. **Position your camera** so your face is clearly visible. 
3. The system will start tracking:
   - **Green Text**: Eyes are Open.
   - **Red Text**: Eyes are Closed / Drowsiness detected.
   - **Alarm**: If your "Drowsy Score" exceeds the threshold (approx. 1 second of closed eyes), the alarm will sound.

4. **Quit**: Press `q` to exit the application.

## Customization

- **Sensitivity**: You can adjust `THRESHOLD` in `main.py` to make the alarm faster or slower to trigger.
- **Sound**: Replace `alaram_sound.mp3` with any audio file of your choice (update the filename in the code if needed).

## Troubleshooting
- **Lighting**: Ensure you are in a well-lit environment for the best detection results.
- **Glasses**: The system attempts to detect eyes through glasses, but heavy reflections may decrease accuracy.

---
*Built for safety and learning purposes.*
