import cv2
import pytesseract

def ocr_core(img):      # This function will handle the core OCR processing of images
    text = pytesseract.image_to_string(img)
    return text


image = cv2.imread('img.png')  # Load the image from file

# get grayscale image
def get_grayscale(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# noise removal
def remove_noise(image):
    return cv2.medianBlur(image, 5)

# thresholding
def thresholding(image):
    return cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

img = get_grayscale(image)
img = remove_noise(img)
img = thresholding(img) # Apply thresholding to get image with only black and white 
print(ocr_core(img))  # Print the text extracted from the image
cv2.imshow('image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite('thres.png', img)
cv2.imwrite('thres.png', img)