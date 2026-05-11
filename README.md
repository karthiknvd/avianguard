# 🦅 AvianGuard: AI-Based Bird Detection & Repellent System

AvianGuard is a state-of-the-art agricultural protection system that utilizes computer vision to detect, track, and repel birds. By leveraging **YOLOv8** for real-time object detection and **ByteTrack** for persistent tracking, the system provides a robust solution for safeguarding crops from avian threats while maintaining a comprehensive log of activity patterns.

---

## 🚀 Key Features

- **Real-Time AI Detection**: Uses YOLOv8 (Small/Nano) optimized for high-speed avian detection.
- **Persistent Tracking**: Implements ByteTrack to maintain consistent Bird IDs across frames, filtering out flickering or noise.
- **30fps Fluid Performance**: Optimized video pipeline using intelligent inference skipping and asynchronous processing to ensure a smooth user experience.
- **Smart Audio Repellent**: Automatically triggers targeted acoustic alarms when persistent threats are verified.
- **Glassmorphic Dashboard**: A professional, modern web interface for live monitoring and data visualization.
- **Deep Analytics**: Real-time charts powered by Chart.js visualizing species counts, peak intrusion times, and alarm history.

---

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **AI/Vision**: Ultralytics YOLOv8, OpenCV, ByteTrack
- **Frontend**: Vanilla HTML5/CSS3 (Glassmorphism), JavaScript
- **Charts**: Chart.js
- **Audio**: Winsound API

---

## 📦 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/avian-guard.git
cd avian-guard
```

### 2. Install Dependencies
Ensure you have Python 3.8+ installed. It is recommended to use a virtual environment.
```bash
pip install -r requirements.txt
```

### 3. Run the Application
```bash
python app.py
```
The application will be accessible at `http://127.0.0.1:5000`.

---

## 📂 Project Structure

```text
avianguard/
├── app.py              # Main Flask entry point & routes
├── video_processor.py  # Core video stream & detection loop
├── detection.py        # YOLOv8 & ByteTrack tracking logic
├── alarm_system.py     # Audio repellent & alarm triggering
├── analysis.py         # CSV data processing for dashboard
├── logs/               # Storage for detections.csv
├── data/               # Storage for uploaded farm videos
├── static/
│   ├── style.css       # Premium Glassmorphic design
│   └── alarm.wav       # Generated alarm audio file
└── templates/
    ├── base.html       # Main layout template
    ├── index.html      # Modern landing page
    ├── detect.html     # Live feed page
    └── analysis.html   # Analytics dashboard
```

---

## ⚙️ How it Works

1. **Upload**: Users upload a farm surveillance video through the modern drag-and-drop interface.
2. **Analysis**: The system processes the video, running YOLOv8 detection every 2nd frame while maintaining tracking IDs on every frame for temporal consistency.
3. **Trigger**: If a bird is detected for more than 5 consecutive frames, the `alarm_system` triggers a localized audio repellent.
4. **Log**: Every verified intrusion is logged to `logs/detections.csv` with timestamp, species, and confidence details.
5. **Visualize**: The dashboard fetches the CSV data and renders real-time analytics for the grower to review.

---

## 🚀 Future Scope

AvianGuard is designed as a foundation for smarter AI-driven agricultural systems.  
Future improvements could include live CCTV integration, drone-based field monitoring, cloud analytics, mobile alerts, and advanced species behavior prediction to help farmers respond faster and reduce crop loss more efficiently.

---

*Safeguarding the future of farming with intelligent vision.* 🌾✨
