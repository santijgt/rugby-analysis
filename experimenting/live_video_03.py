import cv2
from time import perf_counter

run = True
exit_val = ord("q")
cam = cv2.VideoCapture(0)
frame_time = 1/30
SMOOTHING = 0.05

while run:
    t1 = perf_counter()
    ret, frame = cam.read()
    if ret:
        x_axis = frame.shape[1]
        y_axis = frame.shape[0]
        x_middle = x_axis // 2
        y_middle = y_axis // 2

        cv2.rectangle(frame, (x_middle - 50, y_middle - 50), (x_middle + 50, y_middle + 50), (0,0,255), 2)
        cv2.circle(frame, (x_middle, y_middle), 5, (0,0,255) , -1)
        cv2.putText(frame, f"FPS Counter: {1/frame_time:.0f}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,0,255), 2)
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