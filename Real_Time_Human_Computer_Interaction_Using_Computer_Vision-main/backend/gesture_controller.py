import time
from backend.computer_actions import *

last_status = {
    "gesture": "NONE",
    "action": "NONE",
    "last_time": 0
}

COOLDOWN = {
    "OPEN_PALM": 3,
    "FIST": 3,
    "THREE": 4,        # File Explorer
    "FOUR": 4,         # Task Manager
    "ONE": 0.4,        # Volume up
    "TWO": 0.4         # Volume down
}

def process_gesture(gesture):
    current_time = time.time()

    # Ignore noise
    if gesture in ["UNKNOWN", "NO HAND", None]:
        return {"action": "No Action"}

    cooldown = COOLDOWN.get(gesture, 2)

    # If still in cooldown → DO NOTHING, but keep last_status unchanged
    if current_time - last_status["last_time"] < cooldown:
        return {"action": last_status["action"]}

    mapping = {
        "OPEN_PALM": show_desktop,
        "FIST": lock_screen,
        "ONE": volume_up,
        "TWO": volume_down,
        "THREE": open_explorer,
        "FOUR": task_manager
    }

    if gesture in mapping:
        result = mapping[gesture]()

        # ✅ UPDATE shared state ONLY when action is executed
        last_status["gesture"] = gesture
        last_status["action"] = result["action"]
        last_status["last_time"] = current_time

        return result

    return {"action": last_status["action"]}

def get_status():
    return {
        "gesture": last_status["gesture"],
        "action": last_status["action"]
    }