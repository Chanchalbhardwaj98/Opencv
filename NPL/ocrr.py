import cv2
import pytesseract
import os

def ocr_core(img):      # Core OCR function
    text = pytesseract.image_to_string(img)
    return text

# Load the image (use absolute path if needed)
image_path = r"C:\Users\Chanchal Bhardwaj\OneDrive\Desktop\NPL-training\pyy.png"
image = cv2.imread(image_path)

# Check if image loaded
if image is None:
    print(f"Error: Could not load image at {image_path}")
    exit()

# Preprocessing functions
def get_grayscale(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

def remove_noise(image):
    return cv2.medianBlur(image, 5)

def thresholding(image):
    return cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

# Apply preprocessing
img = get_grayscale(image)
img = remove_noise(img)
img = thresholding(img)

# OCR on processed image
print(ocr_core(img))
cv2.imshow('image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
# Save the processed image
