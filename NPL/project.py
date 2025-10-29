import cv2
import pytesseract

# Read image
img = cv2.imread("ntp-stratum.jpg")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Extract text data with bounding boxes
data = pytesseract.image_to_data(img_rgb, output_type=pytesseract.Output.DICT)
n_boxes = len(data['level'])
for i in range(n_boxes):
    (x, y, w, h) = (data['left'][i], data['top'][i], data['width'][i], data['height'][i])
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

# Show image with highlighted text
cv2.imshow('Detected Text', img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Print extracted text
text = pytesseract.image_to_string(img_rgb)
print("Detected Text:")
print(text)
