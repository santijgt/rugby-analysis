import sys
import cv2

print("OpenCV version:", cv2.__version__)

cam = cv2.VideoCapture(0)

if not cam.isOpened():
    print("Couldn't detect a camera")
    sys.exit()
else:
    ret, frame = cam.read()

    if ret:
        print("Resolution dimensions:", frame.shape)
        print("Coordinates 0,0 BGR:", frame[0, 0])
    else:
        print("Couldn't read a frame from the camera")

cam.release()