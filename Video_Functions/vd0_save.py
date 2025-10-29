import cv2

# Open the saved video file
cap = cv2.VideoCapture('my_video.avi')

# Check if the video file opened successfully
if not cap.isOpened():
    print("❌ Error: Could not open video file.")
    exit()

print("▶️ Playing video... Press 'q' to quit.")

# Read and display frames one by one
while cap.isOpened():
    ret, frame = cap.read()

    if not ret:
        print("✅ Video playback finished.")
        break

    cv2.imshow("Playback - my_video.avi", frame)

    # Press 'q' to quit early
    if cv2.waitKey(30) & 0xFF == ord('q'):
        print("🛑 Playback stopped by user.")
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
