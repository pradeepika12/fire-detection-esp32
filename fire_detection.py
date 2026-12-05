import cv2
import numpy as np
import serial
import time

# ESP32 serial connection
ser = serial.Serial('COM4', 115200, timeout=0)
time.sleep(2)

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

fire_frames = 0
FIRE_THRESHOLD = 3
flame_fire = False
last_cmd = None

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    frame = cv2.resize(frame, (640, 480))
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Fire color range (lighter / candle flame)
    lower_fire = np.array([0, 120, 180])
    upper_fire = np.array([35, 255, 255])
    mask = cv2.inRange(hsv, lower_fire, upper_fire)

    # Brightness filter
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    _, bright = cv2.threshold(gray, 190, 255, cv2.THRESH_BINARY)
    fire_mask = cv2.bitwise_and(mask, bright)

    contours, _ = cv2.findContours(
        fire_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    camera_fire = False
    for c in contours:
        if cv2.contourArea(c) > 300:
            camera_fire = True
            break

    # Count consecutive fire frames
    if camera_fire:
        fire_frames += 1
    else:
        fire_frames = 0

    # Read flame sensor status from ESP32
    if ser.in_waiting > 0:
        ch = ser.read().decode(errors='ignore')
        if ch == 'F':
            flame_fire = True
        elif ch == 'N':
            flame_fire = False

    # AND logic: camera + flame sensor
    if fire_frames >= FIRE_THRESHOLD and flame_fire:
        if last_cmd != '1':
            ser.write(b'1')   # LED + buzzer ON
            last_cmd = '1'
        cv2.putText(frame, "REAL FIRE", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    else:
        if last_cmd != '0':
            ser.write(b'0')   # LED + buzzer OFF
            last_cmd = '0'
        cv2.putText(frame, "SAFE", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Fire Detection", frame)
    if cv2.waitKey(1) & 0xFF == 27:   # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()
ser.close()
