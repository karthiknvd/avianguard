import pandas as pd
import os

def get_analysis_data():
    log_file = 'logs/detections.csv'
    if not os.path.exists(log_file):
        return {
            'total_birds': 0,
            'species_counts': {},
            'peak_time': 'N/A',
            'alarms': 0,
            'timeline_labels': [],
            'timeline_data': []
        }
    
    try:
        df = pd.read_csv(log_file)
        if df.empty:
            return {
                'total_birds': 0,
                'species_counts': {},
                'peak_time': 'N/A',
                'alarms': 0,
                'timeline_labels': [],
                'timeline_data': []
            }
            
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        total_birds = len(df)
        species_counts = df['species'].value_counts().to_dict()
        
        alarms_df = df[df['alarm_triggered'].astype(str).str.lower() == 'true']
        alarms = len(alarms_df)
        
        df['hour_min'] = df['timestamp'].dt.strftime('%H:%M:%S')
        peak_time = df['hour_min'].mode()[0] if not df['hour_min'].empty else 'N/A'
        
        timeline = df.groupby('hour_min').size().reset_index(name='count')
        timeline = timeline.tail(20) # get recent events for clean chart
        timeline_labels = timeline['hour_min'].tolist()
        timeline_data = timeline['count'].tolist()
        
        return {
            'total_birds': total_birds,
            'species_counts': species_counts,
            'peak_time': peak_time,
            'alarms': alarms,
            'timeline_labels': timeline_labels,
            'timeline_data': timeline_data
        }
    except Exception as e:
        print("Analysis error:", e)
        return {
            'total_birds': 0,
            'species_counts': {},
            'peak_time': 'N/A',
            'alarms': 0,
            'timeline_labels': [],
            'timeline_data': []
        }
