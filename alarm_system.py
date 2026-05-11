import os
import winsound
import math
import struct
import wave
import time

ALARM_PATH = 'static/alarm.wav'
last_alarm_time = 0

def create_dummy_alarm():
    if not os.path.exists(ALARM_PATH):
        # Create a simple beep wav file
        sample_rate = 44100
        duration = 1.0 # seconds
        freq = 1000.0 # Hz
        
        with wave.open(ALARM_PATH, 'w') as f:
            f.setnchannels(1)
            f.setsampwidth(2)
            f.setframerate(sample_rate)
            
            for i in range(int(sample_rate * duration)):
                value = int(32767.0 * math.sin(2.0 * math.pi * freq * i / sample_rate))
                data = struct.pack('<h', value)
                f.writeframesraw(data)

def trigger_alarm():
    global last_alarm_time
    # Play at most once every 3 seconds
    if time.time() - last_alarm_time > 3.0:
        if os.path.exists(ALARM_PATH):
            winsound.PlaySound(ALARM_PATH, winsound.SND_ASYNC | winsound.SND_FILENAME)
        else:
            winsound.Beep(1000, 1000)
        last_alarm_time = time.time()
        return True
    return False
