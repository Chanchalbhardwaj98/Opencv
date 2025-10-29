import cv2

image = cv2.imread("Images\download.png")

if image is None:
    print("Image not found!")
else:
    print("Image loaded")


    resize = cv2.resize(image, (300, 300))

    cv2.imshow("Original Image", image) 
    cv2.imshow("Resized image", resize)

    cv2.imwrite("resize_output.png", resize)
    cv2.waitKey(0)
    cv2.destroyAllWindows()