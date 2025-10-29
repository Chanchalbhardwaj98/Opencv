import cv2

image = cv2.imread("Images\img.png")

text = "Hey_Chanchal"
cv2.putText(image, "Hey Chanchal How are you?", (50,250), 
            cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 45, 0), 2 )

cv2.imshow("IAdding text", image)
cv2.waitKey(0)
cv2.destroyAllWindows()