import cv2

run = True
exit_val = ord("q")
cam = cv2.VideoCapture(0)

while run:
    ret, frame = cam.read()
    if ret:
        cv2.imshow("Tracker", frame)
        key = cv2.waitKey(1)

        if key == exit_val:
            run = False
    else:
        print("Couldn't read a frame from the camera")
        run = False

print("Exited the program")
cam.release()
cv2.destroyAllWindows()