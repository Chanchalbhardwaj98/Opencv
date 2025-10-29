import cv2
import pytesseract

# Path to your logo image
image_path = r"C:\Users\Chanchal Bhardwaj\OneDrive\Desktop\NPL-training\logos.jpg"

# Load image
img = cv2.imread(image_path)

if img is None:
    print(f"Error: Could not load image at {image_path}")
    exit()

# Step 1: Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Step 2: Remove noise with bilateral filter (keeps edges sharp, good for logos)
filtered = cv2.bilateralFilter(gray, 9, 75, 75)

# Step 3: Apply thresholding to make text pop out
_, thresh = cv2.threshold(filtered, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# Step 4: (Optional) invert if text is white on dark background
inverted = cv2.bitwise_not(thresh)

# Step 5: OCR
custom_config = r'--oem 3 --psm 7'  # Treat the image as a single text line
text = pytesseract.image_to_string(inverted, config=custom_config)

print("Extracted text from logos.jpg:\n")
print(text)
cv2.imshow('Processed Image', inverted)
cv2.waitKey(0)