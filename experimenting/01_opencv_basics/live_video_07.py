import cv2
import numpy as np
from time import perf_counter


# Color HSV outputs [H], [S], [V]:
# Black = [40 - 60], [80 - 110], [5 - 10]
# Red = [0], [200 - 210], [255]
# Blue = [120], [220], [230 - 240]
# Green = [60], [160], [200]
# Offset from middle (dx/dy) is understood as: Moving down and right = Negative and moving up and left = Positive

run = True
exit_val = ord("q")
cam = cv2.VideoCapture(0)
frame_time = 1/30
SMOOTHING = 0.05
BLUR_SIZE = 7
BLUR_SIGMA = 0
UPPER = np.array([130, 255, 255])
LOWER = np.array([110, 110, 110])
MIN_AREA = 500
KERNEL = np.ones((9, 9), np.uint8)

while run:
    t1 = perf_counter()
    ret, frame = cam.read()

    if ret:
        y_axis = frame.shape[0]
        x_axis = frame.shape[1]
        x_middle = x_axis // 2
        y_middle = y_axis // 2

        blurred = cv2.GaussianBlur(frame, (BLUR_SIZE, BLUR_SIZE), BLUR_SIGMA)
        hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)

        cv2.rectangle(frame, (x_middle - 50, y_middle - 50), (x_middle + 50, y_middle + 50), (0,0,255), 2)
        cv2.circle(frame, (x_middle, y_middle), 5, (0,0,255) , -1)
        cv2.putText(frame, f"FPS Counter: {1/frame_time:.0f}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,0,255), 2)

        mask = cv2.inRange(hsv, LOWER, UPPER)

        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, KERNEL)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, KERNEL)

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if contours:
            biggest_contour = max(contours, key = cv2.contourArea)
            contour_area = cv2.contourArea(biggest_contour)
            if contour_area > MIN_AREA:
                cv2.drawContours(frame, [biggest_contour], -1, (0,255,0), 2)

                contour_x, contour_y, contour_w, contour_h = cv2.boundingRect(biggest_contour)
                target_x = contour_x + contour_w//2
                target_y = contour_y + contour_h//2

                cv2.circle(frame, (target_x, target_y), 5, (0,255,0) , -1)
                cv2.line(frame, (x_middle, y_middle), (target_x, target_y), (0,255,255), 2)

                dx = x_middle - target_x
                dy = y_middle - target_y
                cv2.putText(frame, f"Offset from center (x, y): {dx}, {dy}", (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,0,255), 2)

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