# 🏥 ElderCare AI Companion

An AI-powered eldercare monitoring system that tracks health vitals, detects emotions, provides conversational support, and sends emergency alerts to caregivers.

---

## 📁 Project Structure

```
elder/
├── backend/                        # Python Flask API
│   ├── server.py                   # Main Flask app — all API routes
│   ├── requirements.txt            # Python dependencies
│   ├── .env.example                # Environment variables template
│   ├── .env                        # Your secrets (NOT committed)
│   ├── database/
│   │   ├── db.py                   # SQLite schema & connection
│   │   └── eldercare.db            # SQLite database (auto-created)
│   └── modules/
│       ├── alert_manager.py        # Alert logging + email notifications
│       ├── chat_agent.py           # Groq LLM conversational AI
│       ├── digital_twin.py         # Behavioral pattern learning
│       ├── emotion_detector.py     # DeepFace + VADER sentiment analysis
│       ├── fall_detector.py        # OpenCV-based fall detection
│       ├── fitbit_client.py        # Fitbit OAuth2 + data fetching
│       ├── loneliness_score.py     # Loneliness scoring engine
│       ├── risk_engine.py          # Predictive health risk scoring
│       ├── twilio_alerts.py        # Twilio SMS/WhatsApp alerts
│       ├── video_analyzer.py       # Video emotion analysis + Groq report
│       └── vitals_simulator.py     # Fitbit vitals (falls back gracefully)
│
└── frontend/                       # React + Vite frontend
    ├── src/
    │   ├── App.jsx                 # Router + providers
    │   ├── api.js                  # Axios client (points to :5001)
    │   ├── main.jsx                # React entry point
    │   ├── index.css               # Global theme (dark/light)
    │   ├── components/
    │   │   ├── Layout.jsx          # Sidebar + Google Translate + SOS
    │   │   ├── Layout.css
    │   │   ├── MedReminder.jsx     # Medication popup reminder
    │   │   ├── MedReminder.css
    │   │   ├── SOSButton.jsx       # Floating SOS emergency button
    │   │   ├── SOSButton.css
    │   │   ├── VitalCard.jsx       # Reusable vital metric card
    │   │   └── VitalCard.css
    │   ├── context/
    │   │   ├── AuthContext.jsx     # JWT auth state
    │   │   └── ThemeContext.jsx    # Dark/light theme
    │   ├── hooks/
    │   │   └── use3D.js            # 3D particles + card tilt effects
    │   └── pages/
    │       ├── Dashboard.jsx       # Home — vitals, risk, quick actions
    │       ├── LiveMonitor.jsx     # Webcam emotion + fall detection + photo upload
    │       ├── VoiceAssistant.jsx  # AI chat + speech + calming music
    │       ├── HealthAnalytics.jsx # 6 health trend charts
    │       ├── EmotionInsights.jsx # Loneliness, emotion distribution
    │       ├── AlertsPage.jsx      # Alerts + medication reminders
    │       ├── CaregiverDashboard.jsx # Remote patient monitoring
    │       ├── VideoAnalysis.jsx   # Video/screen record emotion analysis
    │       ├── Profile.jsx         # User profile + Fitbit connect
    │       └── Login.jsx           # Register / Sign in
    ├── package.json
    └── vite.config.js              # Dev server on :3000, proxy to :5001
```

---

## 🚀 Quick Start

### 1. Clone & Setup Backend

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
python server.py
# Backend runs on http://localhost:5001
```

### 2. Setup Frontend

```bash
cd frontend
npm install
npm run dev
# Frontend runs on http://localhost:3000
```

### 3. Open the App

Go to **http://localhost:3000** → Register → Start using

---

## 🔑 Required API Keys

| Service | Purpose | Get it at |
|---------|---------|-----------|
| **Groq** | AI chat responses | [console.groq.com](https://console.groq.com) |
| **Fitbit** | Real wearable data | [dev.fitbit.com](https://dev.fitbit.com/apps/new) |
| **Twilio** | Emergency SMS alerts | [console.twilio.com](https://console.twilio.com) |

Only **Groq** is required. Fitbit and Twilio are optional.

---

## ✨ Features

- 📊 **Real-time Health Dashboard** — vitals, risk score, emotion status
- 📷 **Live Emotion Detection** — webcam + photo upload via DeepFace
- 🫀 **Fall Detection** — OpenCV pose analysis with instant SMS alert
- 🎙️ **AI Voice Companion** — Groq LLM chat with speech I/O (EN/HI/TE)
- 🎵 **Calming Music** — 8 generative tunes via Web Audio API
- 📡 **Fitbit Integration** — real heart rate, steps, sleep, SpO2
- 🆘 **SOS Button** — one-tap emergency SMS to caregiver
- 💊 **Medication Reminders** — popup + browser push notification
- 🎬 **Video Analysis** — upload video or screen record YouTube → AI health report
- 🌍 **18-Language Translation** — Google Translate widget in sidebar
- 👨‍⚕️ **Caregiver Dashboard** — remote patient monitoring + PDF reports

---

## 🛠️ Tech Stack

**Backend:** Python, Flask, Flask-SocketIO, DeepFace, OpenCV, Groq LLM, VADER, Twilio, yt-dlp, SQLite

**Frontend:** React 19, Vite, Recharts, Framer Motion, Socket.io-client, Axios, Lucide React
