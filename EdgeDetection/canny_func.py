import cv2

image = cv2.imread("Images/flower.jpeg", cv2.IMREAD_GRAYSCALE)

edges = cv2.Canny(image, 50, 150)

cv2.imshow("original image", image)
cv2.imshow("edges", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()