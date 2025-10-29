import cv2

image = cv2.imread("Images\download.png")

# cv2.circle(image, center, radius, color, thickness)
cv2.circle(image, (80,80), 50, (255, 0, 0), -1)

cv2.imshow("Drwaing circle", image)
cv2.waitKey(0)
cv2.destroyAllWindows(0)
