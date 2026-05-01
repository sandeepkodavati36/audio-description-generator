import cv2
import os

def extract_frames(video_path, output_dir, k=30):
    """
    Extract frames from video using OpenCV.
    Extracts every k-th frame.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise ValueError("Could not open video file")
    
    frame_count = 0
    extracted_count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        if frame_count % k == 0:
            frame_path = os.path.join(output_dir, f"frame_{extracted_count:06d}.jpg")
            cv2.imwrite(frame_path, frame)
            extracted_count += 1
        
        frame_count += 1
    
    cap.release()
    fps = cap.get(cv2.CAP_PROP_FPS)
    return extracted_count, fps