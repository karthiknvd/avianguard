import os
from flask import Flask, render_template, request, redirect, url_for, Response, jsonify
from video_processor import process_video
from analysis import get_analysis_data

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'data/videos'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'video' not in request.files:
        return redirect(request.url)
    file = request.files['video']
    if file.filename == '':
        return redirect(request.url)
    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)
        return redirect(url_for('detect_page', filename=file.filename))

@app.route('/detect/<filename>')
def detect_page(filename):
    return render_template('detect.html', filename=filename)

@app.route('/video_feed/<filename>')
def video_feed(filename):
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    return Response(process_video(filepath),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/analysis')
def analysis_page():
    return render_template('analysis.html')

@app.route('/api/analysis')
def api_analysis():
    data = get_analysis_data()
    return jsonify(data)

if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs('logs', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    
    # Try generating a dummy alarm.wav if it doesn't exist
    from alarm_system import create_dummy_alarm
    create_dummy_alarm()
    
    # Initialize csv
    if not os.path.exists('logs/detections.csv'):
        with open('logs/detections.csv', 'w') as f:
            f.write('timestamp,species,confidence,alarm_triggered\n')
            
    app.run(debug=True, port=5000)
