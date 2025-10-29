import cv2
import pytesseract

# Path to your image (download.png)
image_path = r"C:\Users\Chanchal Bhardwaj\OneDrive\Desktop\NPL-training\download.png"

# Load image
img = cv2.imread(image_path)

if img is None:
    print(f"Error: Could not load image at {image_path}")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply binary threshold
_, binary = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

# Dilate text to make it clearer
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
dilated = cv2.dilate(binary, kernel, iterations=1)

# OCR with a different PSM mode
custom_config = r'--oem 3 --psm 6'
text = pytesseract.image_to_string(dilated, config=custom_config)

print("Extracted text from download.png:\n")
print(text)
cv2.imshow('Processed Image', dilated)
cv2.waitKey(0)