import cv2
import mediapipe as mp
import math
import serial
import time

# ---------- Arduino ----------
arduino = serial.Serial("COM3", 9600)
# Waits 2 seconds so Arduino can reset and initialize.
time.sleep(2)

# ---------- MediaPipe ----------
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

last_command = ""

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    command = "S"

    if results.multi_hand_landmarks:

        hand = results.multi_hand_landmarks[0]

        mp_draw.draw_landmarks(
            frame,
            hand,
            mp_hands.HAND_CONNECTIONS
        )

        wrist = hand.landmark[0]
        middle_base = hand.landmark[9]

        h, w, _ = frame.shape

        x1 = int(wrist.x * w)
        y1 = int(wrist.y * h)

        x2 = int(middle_base.x * w)
        y2 = int(middle_base.y * h)

        cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)

        angle = math.degrees(
            math.atan2(y2 - y1, x2 - x1)
        )

        cv2.putText(
            frame,
            f"Angle: {int(angle)}",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        # ---------- Decision ----------

        if angle < -110:
            command = "F"

        elif angle > -50:
            command = "B"

        else:
            command = "S"

        cv2.putText(
            frame,
            f"CMD: {command}",
            (20, 100),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

    # Send only if changed
    if command != last_command:
        arduino.write(command.encode())
        print("Sent:", command)
        last_command = command

    cv2.imshow("Robot Control", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
arduino.close()
cv2.destroyAllWindows()