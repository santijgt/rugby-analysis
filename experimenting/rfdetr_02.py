import sys
import cv2
from time import perf_counter
from rfdetr import RFDETRNano, RFDETRSmall
from rfdetr.assets.coco_classes import COCO_CLASSES

TARGET_SIZE = 960
VIDEO_PATH = "data/rugby.mp4"
MODEL_CLASS = RFDETRSmall
run = True
exit_val = ord("q")
video = cv2.VideoCapture(VIDEO_PATH)
model = MODEL_CLASS()
predictor = model.inference()
times = []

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

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        start = perf_counter()
        detections = predictor.predict(rgb, threshold=0.5)
        end = perf_counter()
        ms = 1000 * (end - start)
        times.append(ms)

        people = 0
        for box, class_id in zip(detections.xyxy, detections.class_id):
            if COCO_CLASSES[class_id] == "person":
                people += 1
                x1, y1, x2, y2 = box.astype(int)
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

        cv2.putText(frame, f"MS: {ms:.0f}  People: {people}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,0,255), 2)

        cv2.imshow("Tracker", frame)

        key = cv2.waitKey(1)

        if key == exit_val:
            run = False
    else:
        print(f"Video ended ({VIDEO_PATH})")
        run = False

average = sum(times[5:]) / len(times[5:])
print(f"{MODEL_CLASS.__name__}'s average: {average:.0f} ms per frame (without the first 5 frames)")

print("Exited the program")
video.release()
cv2.destroyAllWindows()