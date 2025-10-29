import cv2
img = cv2.imread("ntp-stratum.jpg")
cv2.imshow("Test", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

resized = cv2.resize(img, (400,300))
cropped = img[50:200, 100:300]
flipped = cv2.flip(img, 1)                     # Horizontal flip
rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)


