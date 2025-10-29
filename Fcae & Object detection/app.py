import cv2

face_cascade = cv2.CascadeClassifier("Fcae & Object detection\haarcascade_frontalface_default.xml")

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    detect_faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    # detectMultiScale() - is a function that scan and detect faces in the image.
    # It returns the coordinates of the detected faces in the form of rectangles.

    # scaleFactor -  how much the image size is reduced at each image scale.
    # minNeighbors - how many neighbors each candidate rectangle should have to retain it.

    # 1.1 means reducing the image size by 10% at each scale.
    # 5 means that a rectangle should have at least 5 neighbors to be considered a face.

    for (x, y, w, h) in detect_faces:
        cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2)

    cv2.imshow("Webcam Face Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()

"""
x,y - top=left corner of rect.
(x+w, y+h) - bottom right corner of rect.
face = [
(100,150,80,80) face 1
(250,120,90,90) face 2
]
x -  how far from left side
y - how far from top side
w - width of face (rectangle)
h - height of face (rectangle)
"""


