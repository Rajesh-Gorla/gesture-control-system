from flask import Flask, request, jsonify, render_template, Response
from flask_cors import CORS
from backend.gesture_controller import process_gesture, get_status
from gesture_recognition.gesture_detector import run_gesture_loop
import os
import threading
import cv2

# Absolute path to backend folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "../frontend"),
    static_folder=os.path.join(BASE_DIR, "../frontend"),
    static_url_path=""
)

CORS(app)

# -------------------------------------------------
# Start Gesture Recognition in Background (ONCE)
# -------------------------------------------------
gesture_thread_started = False
@app.before_request
def start_gesture_thread():
    global gesture_thread_started
    if not gesture_thread_started:
        t = threading.Thread(target=run_gesture_loop, daemon=True)
        t.start()
        gesture_thread_started = True




# -------------------------------------------------
# Dashboard
# -------------------------------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -------------------------------------------------
# Gesture API (optional, still usable)
# -------------------------------------------------
@app.route("/gesture", methods=["POST"])
def gesture_api():
    data = request.get_json(silent=True) or {}
    return jsonify(process_gesture(data.get("gesture")))


# -------------------------------------------------
# Status API (Frontend polls this)
# -------------------------------------------------
@app.route("/status", methods=["GET"])
def status_api():
    return jsonify(get_status())


# -------------------------------------------------
# Live Webcam Stream
# -------------------------------------------------
def generate_frames():
    cap = cv2.VideoCapture(0)

    while True:
        success, frame = cap.read()
        if not success:
            break

        _, buffer = cv2.imencode(".jpg", frame)
        frame = buffer.tobytes()

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n" + frame + b"\r\n"
        )

#@app.route("/video")
#def video_feed():
 #   return Response(
  #      generate_frames(),
   #     mimetype="multipart/x-mixed-replace; boundary=frame"
    #)


# -------------------------------------------------
# Main
# -------------------------------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
