import pytesseract
from PIL import Image

# Tesseract config
custom_config = r'--oem 3 --psm 11'

# Open image
img_path = r"Images\signs.webp"
img = Image.open(img_path)

# OCR
text = pytesseract.image_to_string(img, config=custom_config)

print("Extracted text from signs.webp:\n")
print(text)
