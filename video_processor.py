import cv2
import time
import os
from detection import detect_birds
from alarm_system import trigger_alarm
from datetime import datetime
import csv

def log_detection(species, conf, alarm_triggered):
    log_file = 'logs/detections.csv'
    with open(log_file, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now().strftime('%Y-%m-%d %H:%M:%S'), species, f"{conf:.2f}", alarm_triggered])

def process_video(filepath):
    cap = cv2.VideoCapture(filepath)
    fps_target = 30
    frame_time = 1.0 / fps_target
    
    bird_present_frames = 0
    frame_count = 0
    last_detections = []
    
    while cap.isOpened():
        start_time = time.time()
        ret, frame = cap.read()
        if not ret:
            # Reopen the video if it reaches the end for a continuous loop demo
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue
            
        # Optimization: Only run detection every 2nd frame to ensure smooth 30fps
        # The tracker is stable enough to handle this "sparse" detection
        if frame_count % 2 == 0:
            last_detections = detect_birds(frame)
        
        frame_count += 1
        
        alarm_triggered = False
        if len(last_detections) > 0:
            bird_present_frames += 1
            # Require 5 continuous frames to trigger alarm
            if bird_present_frames > 5:
                alarm_triggered = trigger_alarm()
                
            for det in last_detections:
                x1, y1, x2, y2 = det['bbox']
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
                
                # Show Track ID if available
                track_id_str = f"ID:{det['id']} " if 'id' in det else ""
                label = f"{track_id_str}{det['species']} {det['confidence']*100:.1f}%"
                
                cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                
                # Log sparsity logic
                if alarm_triggered or (bird_present_frames % 30 == 1):
                    log_detection(det['species'], det['confidence'], alarm_triggered)
        else:
            bird_present_frames = 0
            
        if alarm_triggered or (bird_present_frames > 5 and bird_present_frames % 10 < 5):
            cv2.putText(frame, "ALARM TRIGGERED!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)

        ret, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
        
        # Calculate how much time we spent and sleep for the remainder to hit 30fps
        elapsed_time = time.time() - start_time
        sleep_time = frame_time - elapsed_time
        if sleep_time > 0:
            time.sleep(sleep_time)
               
    cap.release()
