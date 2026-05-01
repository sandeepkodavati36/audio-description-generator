import cv2
import numpy as np
import os

def detect_scenes(frame_dir, threshold=30):
    """
    Detect scene boundaries using pixel difference.
    Returns list of frame indices where scenes change.
    """
    frames = sorted([f for f in os.listdir(frame_dir) if f.endswith('.jpg')])
    if not frames:
        return []
    
    scene_changes = []
    prev_frame = None
    
    for i, frame_file in enumerate(frames):
        frame_path = os.path.join(frame_dir, frame_file)
        frame = cv2.imread(frame_path)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        if prev_frame is not None:
            diff = cv2.absdiff(gray, prev_frame)
            mean_diff = np.mean(diff)
            if mean_diff > threshold:
                scene_changes.append(i)
        
        prev_frame = gray
    
    return scene_changes