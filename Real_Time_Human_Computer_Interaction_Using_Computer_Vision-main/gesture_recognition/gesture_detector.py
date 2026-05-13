# gesture_recognition/gesture_detector.py
import cv2
import mediapipe as mp
import math
from backend.gesture_controller import process_gesture

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

cap = None
running = False


def finger_up(lm, tip, pip):
    return lm[tip].y < lm[pip].y


def detect_gesture(lm):
    index = finger_up(lm, 8, 6)
    middle = finger_up(lm, 12, 10)
    ring = finger_up(lm, 16, 14)
    pinky = finger_up(lm, 20, 18)

    fingers = [index, middle, ring, pinky]
    count = fingers.count(True)

    if count == 0:
        return "FIST"

    if count == 4:
        return "OPEN_PALM"

    if count == 1 and index:
        return "ONE"

    if count == 2 and index and middle:
        return "TWO"

    if count == 3:
        return "THREE"

   

   
    return "UNKNOWN"


def run_gesture_loop():
    global cap, running
    cap = cv2.VideoCapture(0)
    running = True

    while running:
        success, frame = cap.read()
        if not success:
            continue

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(rgb)

        gesture = "NO HAND"

        if result.multi_hand_landmarks:
            for hand in result.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)
                gesture = detect_gesture(hand.landmark)
                process_gesture(gesture)

        # Debug window (optional – you can remove later)
        cv2.rectangle(frame, (0, 0), (frame.shape[1], 80), (0, 0, 0), -1)
        cv2.putText(
            frame,
            f"GESTURE: {gesture}",
            (30, 55),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.4,
            (0, 255, 0),
            3
        )

        cv2.imshow("Gesture Debug Window", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


def stop_gesture_loop():
    global running
    running = False