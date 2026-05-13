import subprocess
import sys
import time

PYTHON = sys.executable  # uses .venv python

print("\n🖐 Gesture Control System")
print("--------------------------")
print("Starting Backend + Gesture Recognition...\n")

# Start Flask backend as module
backend_process = subprocess.Popen(
    [PYTHON, "-m", "backend.app"]
)

# Small delay to let backend initialize
time.sleep(2)

# Start Gesture Recognition as module
gesture_process = subprocess.Popen(
    [PYTHON, "-m", "gesture_recognition.gesture_detector"]
)

print("\n✅ Backend and Gesture Recognition are running")
print("📌 Press CTRL + C to stop the system\n")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\n🛑 Stopping system...")
    backend_process.terminate()
    gesture_process.terminate()
    sys.exit(0)