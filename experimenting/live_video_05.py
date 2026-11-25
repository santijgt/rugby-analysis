import cv2
import numpy as np
from time import perf_counter


# Color HSV outputs [H], [S], [V]:
# Black = [40 - 60], [80 - 110], [5 - 10]
# Red = [0], [200 - 210], [255]
# Blue = [120], [220], [230 - 240]
# Green = [60], [160], [200]

run = True
exit_val = ord("q")
cam = cv2.VideoCapture(0)
frame_time = 1/30
SMOOTHING = 0.05
BLUR = 11
BLUR_SIZE = 1
UPPER = np.array([130, 255, 255])
LOWER = np.array([110, 110, 110])

while run:
    t1 = perf_counter()
    ret, frame = cam.read()

    if ret:
        y_axis = frame.shape[0]
        x_axis = frame.shape[1]
        x_middle = x_axis // 2
        y_middle = y_axis // 2

        blurred = cv2.GaussianBlur(frame, (BLUR, BLUR), BLUR_SIZE)
        hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)
        middle_frame_pixel = hsv[y_middle, x_middle]

        cv2.rectangle(frame, (x_middle - 50, y_middle - 50), (x_middle + 50, y_middle + 50), (0,0,255), 2)
        cv2.circle(frame, (x_middle, y_middle), 5, (0,0,255) , -1)

        cv2.putText(frame, f"FPS Counter: {1/frame_time:.0f}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,0,255), 2)
        cv2.putText(frame, f"HSV middle frame: H = {middle_frame_pixel[0]}, S = {middle_frame_pixel[1]}, V = {middle_frame_pixel[2]}",
                    (10, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,255,0), 2)

        mask = cv2.inRange(hsv, LOWER, UPPER)

        cv2.imshow("Mask", mask)
        cv2.imshow("Tracker", frame)

        key = cv2.waitKey(1)

        if key == exit_val:
            run = False
    else:
        print("Couldn't read a frame from the camera")
        run = False

    t2 = perf_counter()
    new_time = t2 - t1
    frame_time = frame_time * (1 - SMOOTHING) + new_time * SMOOTHING

print("Exited the program")
cam.release()
cv2.destroyAllWindows()