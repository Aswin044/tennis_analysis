import cv2
import os

video_path = "output_videos/output_video.avi"
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error opening video")
    exit()

total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
frames_to_extract = [total_frames // 4, total_frames // 2, 3 * total_frames // 4]

for i, frame_idx in enumerate(frames_to_extract):
    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
    ret, frame = cap.read()
    if ret:
        output_path = f"output_videos/screenshot_{i+1}.jpeg"
        cv2.imwrite(output_path, frame)
        print(f"Saved {output_path}")

cap.release()
