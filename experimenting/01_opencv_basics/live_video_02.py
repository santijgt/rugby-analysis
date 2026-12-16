import cv2

run = True
exit_val = ord("q")
cam = cv2.VideoCapture(0)

while run:
    ret, frame = cam.read()
    if ret:
        x_axis = frame.shape[1]
        y_axis = frame.shape[0]
        x_middle = x_axis // 2
        y_middle = y_axis // 2

        cv2.rectangle(frame, (x_middle - 50, y_middle - 50), (x_middle + 50, y_middle + 50), (0,0,255), 2)
        cv2.circle(frame, (x_middle, y_middle), 5, (0,0,255) , -1)
        cv2.putText(frame, "TextBox", (x_axis - 150, y_axis - 25), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)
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