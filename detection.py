from ultralytics import YOLO

model = None
# For demonstration purposes of having multiple bird classes, we randomly assign one to any "bird" detected by YOLO
SPECIES_MAP = ['Crow', 'Pigeon', 'Sparrow', 'Parrot']

def get_model():
    global model
    if model is None:
        # Revert to Nano for speed, accuracy is maintained via 640px and tracking
        model = YOLO('yolov8n.pt') 
    return model

def detect_birds(frame):
    net = get_model()
    # Use .track() instead of just calling the model to maintain state between frames
    # Persist=True allows the model to track IDs across the stream
    results = net.track(frame, persist=True, stream=False, verbose=False, imgsz=640, conf=0.25)
    
    detections = []
    # Bird class is 14 in COCO
    for r in results:
        boxes = r.boxes
        if boxes.id is not None:
            # If we have tracked IDs, we can use them for even better filtering
            ids = boxes.id.cpu().numpy().astype(int)
            for box, obj_id in zip(boxes, ids):
                cls_id = int(box.cls[0])
                if cls_id == 14: # bird
                    conf = float(box.conf[0])
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    # Now we can use the actual track ID for species mapping (more stable)
                    species = SPECIES_MAP[obj_id % len(SPECIES_MAP)]
                    detections.append({
                        'id': obj_id,
                        'species': species,
                        'confidence': conf,
                        'bbox': (x1, y1, x2, y2)
                    })
        else:
            # Fallback to standard detection if tracking fails for a frame
            for box in boxes:
                cls_id = int(box.cls[0])
                if cls_id == 14:
                    conf = float(box.conf[0])
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    species = SPECIES_MAP[(x1 + y1) % len(SPECIES_MAP)]
                    detections.append({
                        'species': species,
                        'confidence': conf,
                        'bbox': (x1, y1, x2, y2)
                    })
    return detections
