import cv2

image = cv2.imread("Images\logo.jpg")

if image is None:
    print("Error: Image Not Found!")
else: 
    print("Image loaded seccessfully.")

cv2.imshow("Logo", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
