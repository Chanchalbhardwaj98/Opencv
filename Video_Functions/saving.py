import cv2
import os

# 🔹 Full path or relative path of your video file
video_path = 'my_video.avi'

# Check if file actually exists
if not os.path.exists(video_path):
    print(f" File not found: {video_path}")
    exit()

# Try to open the video
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print(" Error: Could not open the video file.")
    exit()

print(" Playing video... Press 'q' to quit.")

while True:
    ret, frame = cap.read()

    if not ret:
        print(" Video playback finished.")
        break

    # Show the video frame
    cv2.imshow("Playback - my_video.avi", frame)

    # Press 'q' to stop playback early
    if cv2.waitKey(25) & 0xFF == ord('q'):
        print(" Playback stopped by user.")
        break

# Clean up
cap.release()
cv2.destroyAllWindows()
