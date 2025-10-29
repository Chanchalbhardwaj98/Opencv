import cv2

image  =  cv2.imread("Images\download.png")

if image is not None:
    h, w, c = image.shape
    print(f"Image loaded:\nHeight: {h}\nWidhth: {w}\nColor: {c}")
else:
    print("Could not load image")
    