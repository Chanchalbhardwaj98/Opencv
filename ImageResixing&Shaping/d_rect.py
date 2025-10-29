import cv2

image = cv2.imread("Images\download.png")

pt1 = (50,50)
pt2 = (100,105)
color = (0, 0, 255)
thickness = 3

cv2.rectangle(image, pt1, pt2, color, thickness)

cv2.imshow("Image focusing Rectangle", image)
cv2.waitKey(0)
cv2.destroyAllWindows()