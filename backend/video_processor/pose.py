import cv2
import mediapipe as mp
from pathlib import Path

mp_pose = mp.solutions.pose
pose = mp_pose.Pose(static_image_mode=False)

def process_video(video_path: str):
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError("Cannot open video")

    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = pose.process(rgb)

        if results.pose_landmarks:
            landmarks = results.pose_landmarks.landmark

            # For now: print first landmark every 30 frames
            if frame_count % 30 == 0:
                first = landmarks[0]
                print(
                    f"Frame {frame_count}: "
                    f"x={first.x:.3f}, y={first.y:.3f}, z={first.z:.3f}"
                )

    cap.release()
