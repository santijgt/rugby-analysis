import sys
import cv2
from time import perf_counter
from pathlib import Path
from ultralytics import YOLO

SCRIPT_DIR = Path(__file__).parent
TARGET_SIZE = 960
VIDEO_PATH = "data/personal_tracking.mp4"
run = True
exit_val = ord("q")
video = cv2.VideoCapture(VIDEO_PATH)
frame_time = 1/30
model = YOLO(SCRIPT_DIR / "yolo26n.pt")

if not video.isOpened():
    print(f"Couldn't open {VIDEO_PATH}")
    sys.exit()
else:
    print(VIDEO_PATH)


while run:
    ret, frame = video.read()

    if ret:
        x_axis = frame.shape[1]
        frame = cv2.resize(frame, dsize=None, fx=TARGET_SIZE/x_axis, fy=TARGET_SIZE/x_axis, interpolation=cv2.INTER_AREA)

        yolo_start = perf_counter()
        results = model(frame)
        yolo_end = perf_counter()
        yolo_ms = 1000 * (yolo_end - yolo_start)
        frame = results[0].plot()

        cv2.putText(frame, f"MS per frame: {yolo_ms:.0f}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,0,255), 2)

        cv2.imshow("Tracker", frame)

        key = cv2.waitKey(1)

        if key == exit_val:
            run = False
    else:
        print(f"Video ended ({VIDEO_PATH})")
        run = False

print("Exited the program")
video.release()
cv2.destroyAllWindows()