🖐 Gesture Control System
Real-Time Human–Computer Interaction Using Computer Vision
📌 Overview

The Gesture Control System is a real-time Human–Computer Interaction (HCI) application that allows users to control system-level operations using hand gestures captured via webcam.
It combines MediaPipe, OpenCV, and Flask to provide live gesture recognition, backend processing, and a web-based dashboard.

This project demonstrates the integration of Computer Vision, Backend APIs, and Frontend Dashboards into a single, responsive system.

✨ Features

🎥 Real-time webcam-based hand gesture detection

🖐 Gesture-to-action mapping (volume, explorer, lock screen, etc.)

🌐 Flask backend with REST APIs

📊 Live web dashboard showing:

System status

Detected gesture

Last executed action

Live camera feed

⏳ Cooldown logic to prevent repeated actions

⚙️ Menu-based system launcher (system.py)

🧠 Modular and scalable project structure

🧠 Supported Gestures & Actions
Gesture	Action
OPEN PALM	Show Desktop
FIST	Lock Screen
ONE	Volume Up
TWO	Volume Down
THREE	Open File Explorer
FOUR	Open Task Manager

Repeated triggers are prevented using cooldown logic for a smooth user experience.

🏗 Project Structure
Chotu/
│
├── backend/
│   ├── __init__.py
│   ├── app.py
│   ├── gesture_controller.py
│   ├── computer_actions.py
│
├── gesture_recognition/
│   ├── __init__.py
│   ├── gesture_detector.py
│   ├── gesture_utils.py
│
├── frontend/
│   ├── index.html
│   ├── script.js
│   ├── style.css
│
├── system.py
├── README.md
├── requirements.txt
└── .venv/
⚙️ Technologies Used

Python 3.10

OpenCV

MediaPipe

Flask & Flask-CORS

HTML, CSS, JavaScript

Virtual Environment (.venv)

🚀 Installation & Setup
1️⃣ Clone the Repository
git clone <your-repo-url>
cd Chotu
2️⃣ Create & Activate Virtual Environment
python -m venv .venv
.\.venv\Scripts\activate
3️⃣ Install Dependencies
pip install -r requirements.txt
▶️ How to Run the System
✅ Start Everything (Recommended)
python system.py

Select:

3. Start BOTH (Backend + Gesture Recognition)

This will:

Start Flask backend

Start gesture recognition webcam

Enable live dashboard updates

🌐 Access the Dashboard

Open your browser and go to:

http://127.0.0.1:5000/
🧪 How It Works (Flow)
Webcam
  ↓
MediaPipe Hand Tracking
  ↓
Gesture Detection Logic
  ↓
Action Execution
  ↓
Shared Backend State
  ↓
Flask /status API
  ↓
Live Web Dashboard
🛡 Stability Improvements

Cooldown mechanism prevents repeated action triggering

Noise gestures (NO HAND / UNKNOWN) are ignored

Backend state is synchronized with frontend UI

Modular package-based execution using python -m

📈 Future Enhancements

WebSocket-based real-time updates

Gesture confidence & smoothing

Start/Stop gesture control from UI

Multi-user gesture profiles

Packaging as a Windows .exe

🎓 Academic & Practical Relevance

This project is suitable for:

Final Year Engineering Projects

Hackathons & Technical Expos

Computer Vision Demonstrations

Human–Computer Interaction Research

👨‍💻 Author

Babi Azees
📍 India
🎯 Focus: AI • ML • Computer Vision • Full-Stack Systems

📜 License

This project is open for educational and personal use.