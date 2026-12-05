# Image Processing-Based Fire Detection System

A real-time fire detection system that combines webcam image processing (Python, OpenCV) with a flame sensor on an ESP32. An alert is triggered only when both agree, which reduces false alarms.

## Problem
Camera-only fire detection gives false alarms (orange or bright objects), and sensor-only detection can miss context. Combining both gives more reliable detection.

## Components Used
- ESP32 development board
- Flame sensor
- LED and buzzer (active-low)
- Laptop Webcam
- Python 3, OpenCV, NumPy, PySerial
- Blynk IoT (remote alerts)

## Pin Connections
| Component | ESP32 Pin |
|---|---|
| Flame sensor (digital out) | GPIO 4 |
| LED | GPIO 23 |
| Buzzer | GPIO 22 |

## How It Works
1. Python reads webcam frames and converts them to HSV.
2. A fire-color mask and a brightness threshold are combined to find bright fire-like regions.
3. A region larger than 300 pixels counts as camera fire. It must appear for 3 consecutive frames to confirm.
4. ESP32 reads the flame sensor and sends 'F' (fire) or 'N' (no fire) to Python over serial every 300 ms.
5. Python applies AND logic: camera fire AND flame sensor fire.
6. If both are true, Python sends '1' to ESP32, which turns on the LED and buzzer and sends a Blynk notification.
7. When the condition clears, Python sends '0' to turn them off.

## Demo Video
[Watch the demo video](demo.mp4)

## Setup
1. Open esp32_fire_detection.ino and set your WiFi name, password and Blynk credentials (placeholders in code).
2. Upload the code to ESP32 using Arduino IDE.
3. Install Python libraries: `pip install opencv-python numpy pyserial`
4. Set the correct COM port in fire_detection.py (default COM4).
5. Run `python fire_detection.py`. Press ESC to exit.

## Files
- esp32_fire_detection.ino: ESP32 code
- fire_detection.py: Python image processing code

## What I Learned
- Image processing with OpenCV (HSV color masking, thresholding, contours)
- Serial communication between Python and ESP32
- Sensor fusion (camera + sensor) to reduce false alarms
- IoT alerts using Blynk
- Debugging hardware and software together

## Future Improvements
- Use ESP32-CAM for a standalone system
- Replace color rules with a CNN-based fire classifier
- Add smoke and temperature sensors
- Use MQTT for faster, more flexible alerts
