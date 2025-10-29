import cv2

image = cv2.imread("Images\download.png")

if image is None:
    print("could not load image")
else:
    (h,w) = image.shape[:2]

    center = (w//2 , h//2)
    M = cv2.getRotationMatrix2D(center, 90, 1.0)
    rotated = cv2.warpAffine(image, M, (w, h))

    # flipped_horizontal = cv2.flip(image, 1)
    # flipped_vertical = cv2.flip(image, 0)
    # flipped_both = cv2.flip(image, -1)

    cv2.imshow("Original", image)
    cv2.imshow("Rotated 90 degree", rotated)
    # cv2.imshow("Flipped Horizontal", flipped_horizontal)
    # cv2.imshow("Flipped vertical", flipped_vertical)
    # cv2.imshow("Flipped both", flipped_both)



    cv2.waitKey(0)
    cv2.destroyAllWindows()

    
